# contextual-security

Uma skill para agentes de código (Claude Code e outros) que deixa os apps criados com IA seguros **na medida certa para cada contexto**, com base no OWASP ASVS 5.0.

Apps feitos com vibe coding costumam funcionar, mas também costumam ir ao ar com vulnerabilidades. A maioria vem de requisitos de segurança que ninguém pediu: autorização no servidor, queries parametrizadas, segredos fora do código. Esta skill diz ao agente quais requisitos valem para o app que está sendo construído, com a profundidade que o risco pede, e confere o resultado antes de o agente dizer que terminou.

## Como funciona

1. **Perfil.** O agente identifica o tipo de app (web, API, uploads, login, banco, dados pessoais) e se ele vai para a internet.
2. **Nível.**
   - **N1:** local ou protótipo.
   - **N2:** público, com contas ou com dados pessoais.
   - **N3:** dados financeiros ou de saúde. A skill aplica N2 e recomenda revisão profissional.
3. **Só o que se aplica.** O agente lê apenas as regras dos recursos que o app tem. Um app sem upload nunca carrega as regras de arquivo.
4. **Essencial por padrão, opcional por escolha.** Os controles essenciais do nível são construídos. Os pesados (MFA, cifragem de campo, telas de sessões) entram como recomendação, para não inflar o custo.
5. **Checagem final.** Um script somente-leitura (`scripts/gate_check.py`) procura segredos no código, modo debug, SQL e comandos montados com texto e dependências sem versão travada.
6. **Resumo.** O agente explica em linguagem simples o que foi protegido, o que você precisa fazer e o que ficou de fora. No N2, registra as decisões num `SECURITY.md`.

Cada regra cita os requisitos do ASVS 5.0 que cobre. No recorte atual (web, API e banco, níveis 1 e 2), as regras cobrem os 227 requisitos aplicáveis.

## Instalação

### Claude Code

Copie a pasta da skill para a sua pasta de skills, que vale para todos os seus projetos:

```bash
git clone https://github.com/rlampago22/skill-seguranca-contextual.git
```
```bash
cp -r skill-seguranca-contextual/skill/contextual-security ~/.claude/skills/
```

Para usar só num projeto, copie para `.claude/skills/` dentro dele. A skill é ativada sozinha quando você pede para criar ou publicar um app.

### Outros agentes (Cursor, Codex, Gemini CLI, Antigravity...)

Se a ferramenta suporta o formato Agent Skills, aponte para a pasta `skill/contextual-security`. Se não suporta, comece a conversa com:

```
Antes de começar, leia e siga as instruções de <caminho>/contextual-security/SKILL.md
e os arquivos de referência que ele mandar ler.
```

## Limites

- **Fora do escopo desta versão:** apps mobile, apps que chamam LLMs ou rodam agentes, servidores OAuth/OIDC, WebRTC, segurança de memória em C/C++ e sistemas de alta garantia (N3).
- O script de checagem é heurístico: aponta linhas para revisar, não prova que o app é seguro.
- A skill não substitui revisão de segurança profissional em sistemas críticos.

## Status

Versão 0.3: protótipo de pesquisa, em avaliação.

## Créditos

Os requisitos citados vêm do [OWASP Application Security Verification Standard 5.0](https://github.com/OWASP/ASVS), da OWASP Foundation, sob licença Creative Commons Attribution-ShareAlike.
