# Career Skill Kit — v1.3 compartilhável

15 skills genéricas em português para Claude Code, Google Antigravity e Codex. Nenhum perfil profissional real, currículo, histórico pessoal ou candidatura acompanha este kit.

## Instalação global — sem Git, login ou clonagem

Com o repositório público, basta Python 3.9+ e conexão à internet. Baixe [install.py](https://raw.githubusercontent.com/nickkjj/career-skill-kit/main/install.py) e execute:

```sh
python install.py all
```

Para instalar apenas em um agente:

```sh
python install.py claude
python install.py antigravity
python install.py codex
```

No Linux/macOS, use python3 se necessário. O instalador baixa as 15 skills diretamente, sem clonar o repositório e sem GitHub CLI. Abra uma nova sessão em qualquer pasta.

| Agente | Exemplo | Diretório pessoal padrão |
|---|---|---|
| Claude Code | /carreira-curriculo | ~/.claude/skills |
| Codex | $carreira-curriculo | ~/.agents/skills |
| Antigravity | Execute carreira-curriculo | ~/.gemini/config/skills |

### Alternativa: ZIP

Baixe [o ZIP do repositório](https://github.com/nickkjj/career-skill-kit/archive/refs/heads/main.zip), extraia e execute instalar-windows.bat ou sh instalar-linux-macos.sh. O instalador usa os arquivos locais quando estão disponíveis.

## Catálogo

- carreira-buscar-vagas — pesquisa e triagem de vagas
- carreira-analisar-vaga — análise de aderência
- carreira-mapear-requisitos — frequência de requisitos
- carreira-competencias — inventário de evidências
- carreira-posicionamento — estratégia profissional
- carreira-curriculo — auditoria e adaptação de CV
- carreira-cover-letter — cartas de apresentação
- carreira-linkedin — otimização de perfil
- carreira-networking — contatos e conteúdo
- carreira-candidaturas — acompanhamento
- carreira-estudos — mentoria adaptativa
- carreira-portfolio — projetos demonstráveis
- carreira-entrevistas — preparação e simulação
- carreira-internacional — oportunidades e contratos
- carreira-startup — avaliação de startups

## Atualização e instalação opcional

A pasta skills/ é a fonte canônica. Para atualizar, baixe o instalador mais recente e execute com --update. Com Python 3.9+, execute:

```sh
python install.py all
python install.py claude --update
python install.py codex --dry-run
```

No Windows, instalar-windows.bat; no Linux/macOS, sh instalar-linux-macos.sh. O padrão é escopo global; quando as 15 skills não estão disponíveis localmente, o instalador baixa somente os arquivos Markdown necessários do GitHub público. Use --scope project para sincronizar as cópias no workspace. O padrão preserva arquivos divergentes; --update substitui somente as cópias de SKILL.md.

## Uso sem instalar

Anexe o SKILL.md desejado à conversa. Para Claude Web, compacte individualmente a pasta da skill (incluindo SKILL.md) e importe pela interface de habilidades, quando disponível.

## Privacidade

Não coloque dados reais no repositório compartilhado, mesmo privado. Forneça os dados na conversa de sua própria conta, somente quando necessário. Os modelos em templates/ são vazios. As pastas private/, state/ e outputs/ são ignoradas pelo Git, mas isso não protege dados já versionados: revise git status e git diff --cached antes de qualquer commit. Não publique materiais de terceiros sem autorização.

As skills são procedimentos, não serviços autônomos: nenhuma candidatura, contato, agendamento ou monitoramento é executado automaticamente. A disponibilidade de recursos varia por agente.
