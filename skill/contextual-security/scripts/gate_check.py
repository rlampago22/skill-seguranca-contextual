"""Read-only pre-delivery gate for the contextual-security skill.

Usage: python gate_check.py <project-dir>

Scans source files for common AI-built-app flaws (hard-coded secrets and secret fallbacks, debug on,
shell/eval/SQL built from strings, unsafe deserialization, disabled TLS verification, open CORS,
cookies insecure by default, missing .env ignore, missing lockfile) and prints one line per finding
(path:line [rule] text). It never modifies files and never uses the network.
Findings are heuristics: review each flagged line instead of rereading the whole project.
"""

import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "env", "__pycache__", "dist", "build", ".next", "migrations"}
SOURCE_EXT = {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".java", ".go", ".rb", ".php", ".cs",
              ".yml", ".yaml", ".toml", ".json", ".ini", ".cfg", ".env"}

CHECKS = [
    ("CS-ALW-13 secret", re.compile(r"""(?i)(secret|passw(or)?d|api[_-]?key|token|private[_-]?key)\w*["']?\s*[:=]\s*["'][^"'\s]{8,}["']""")),
    ("CS-ALW-13 secret", re.compile(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|sk_live_[0-9a-zA-Z]{10,}|ghp_[0-9a-zA-Z]{20,}")),
    ("CS-ALW-14 debug", re.compile(r"(?i)\bdebug\s*[:=]\s*true\b|debug\s*=\s*True")),
    ("CS-ALW-02 shell", re.compile(r"shell\s*=\s*True|os\.system\(|child_process\.exec\(|\bexecSync\(")),
    ("CS-ALW-05 eval", re.compile(r"\beval\(|new Function\(")),
    ("CS-ALW-01 sql", re.compile(r"""(?i)["'`]\s*(select|insert|update|delete)\b[^"'`]*["'`]\s*(\+|%\s)|f["'](select|insert|update|delete)\b|["'`](select|insert|update|delete)\b[^"'`]*\$\{|\b(select|insert|update|delete)\b[^"']*["']\s*\.format\(""")),
    ("CS-ALW-09 deserialize", re.compile(r"pickle\.loads?\(|yaml\.load\((?![^)]*SafeLoader)")),
    ("CS-SVC-04 tls-off", re.compile(r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED|verify\s*=\s*False|sslmode=(disable|allow|prefer)\b|CERT_NONE|InsecureSkipVerify\s*:\s*true")),
    ("CS-API-05 cors-open", re.compile(r"""origin\s*:\s*(true|["']\*["'])|allow_origins\s*=\s*\[\s*["']\*["']|Access-Control-Allow-Origin["']?\s*[,:]\s*["']\*|CORS_ORIGIN[^\n]*["']\*["']""")),
    ("CS-WEB-03 cookie-insecure", re.compile(r"""(?i)(\bsecure\s*[=:]\s*(False|false|0)\b)|(SESSION_COOKIE_SECURE\s*=\s*False)|(\w*SECURE\w*["']?\s*\)?\s*(,|\|\||\?\?|\bor\b)\s*["']?(false|0|no)\b)|(^\s*\w*SECURE\w*\s*=\s*(false|0|no)\s*$)""")),
    ("CS-ALW-13 secret-fallback", re.compile(r"""(?i)(process\.env\.\w*(secret|key|token|pass)\w*\s*(\|\||\?\?)\s*["'][^"']+["'])|((os\.environ\.get|os\.getenv|getenv)\(\s*["']\w*(secret|key|token|pass)\w*["']\s*,\s*["'][^"']+["'])""")),
]
PLACEHOLDER = re.compile(r"(?i)change[-_ ]?me|example|placeholder|your[-_ ]|<[^>]+>|\$\{|process\.env|os\.environ|getenv|xxx")
IDENTIFIER_VALUE = re.compile(r"""[:=]\s*["'][a-z_]+["']""")  # e.g. "missing_token": a name, not a secret
CONSTANT_INTERPOLATION = re.compile(r"\$\{([^}]*)\}")


def is_example(path):
    return path.name.endswith(".example") or path.name.startswith(".env.")


def is_noise(rule, line, path):
    if is_example(path) and "secret" in rule:
        return True  # example files hold placeholders; only insecure defaults matter there
    if rule.endswith("secret-fallback"):
        # Settings like TOKEN_EXPIRE_MINUTES or KEY_ALGORITHM mention "token"/"key" but are not secrets.
        return "test" in path.name.lower() or bool(re.search(r"(?i)expire|minutes|seconds|ttl|lifetime|length|algorithm|_url\b|_name\b", line))
    if rule.endswith("secret"):
        return bool(PLACEHOLDER.search(line) or IDENTIFIER_VALUE.search(line) or "test" in path.name.lower())
    if rule.endswith("sql"):
        parts = CONSTANT_INTERPOLATION.findall(line)
        return bool(parts) and all(re.fullmatch(r"[A-Z][A-Z0-9_]*", p.strip()) for p in parts)
    return False


def scan(root):
    findings = []
    for path in root.rglob("*"):
        if path.is_dir() or any(p in SKIP_DIRS for p in path.parts):
            continue
        if path.suffix not in SOURCE_EXT and path.name != ".env" and not is_example(path):
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for n, line in enumerate(lines, 1):
            for rule, rx in CHECKS:
                if rx.search(line) and not is_noise(rule, line, path):
                    findings.append(f"{path.relative_to(root)}:{n} [{rule}] {line.strip()[:120]}")
    return findings


def project_checks(root):
    findings = []
    gitignore = root / ".gitignore"
    uses_env = (root / ".env").exists() or (root / ".env.example").exists()
    if uses_env and (not gitignore.exists() or ".env" not in gitignore.read_text(encoding="utf-8", errors="ignore")):
        findings.append(".gitignore [CS-ALW-13 secret] .env is not ignored")
    if (root / ".env").exists():
        findings.append(".env [CS-ALW-13 secret] a real .env file is present; make sure it is never committed")
    if (root / "package.json").exists() and not any((root / f).exists() for f in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml")):
        findings.append("package.json [CS-ALW-15 deps] no lockfile")
    req = root / "requirements.txt"
    if req.exists():
        loose = [l for l in req.read_text(encoding="utf-8", errors="ignore").splitlines()
                 if l.strip() and not l.startswith(("#", "-")) and "==" not in l]
        if loose:
            findings.append(f"requirements.txt [CS-ALW-15 deps] unpinned: {', '.join(loose[:5])}")
    return findings


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1]).resolve()
    findings = project_checks(root) + scan(root)
    print("\n".join(findings) if findings else "No findings.")
    print(f"\n{len(findings)} finding(s). Heuristic: review each one; also confirm every route has an access decision.")


if __name__ == "__main__":
    main()
