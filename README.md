# Career Skill Kit — v1.2 compartilhável

15 skills genéricas em português para Claude Code, Google Antigravity e Codex. Nenhum perfil profissional real, currículo, histórico pessoal ou candidatura acompanha este kit.

## Instalação global — sem clonar

Instale ou atualize o [GitHub CLI](https://cli.github.com/), aceite o convite de acesso ao repositório privado e autentique com `gh auth login`. A função `gh skill` está em preview: confira `gh skill install --help`.

Escolha o agente (ou execute os três comandos):

```sh
gh skill install nickkjj/career-skill-kit --all --agent claude-code --scope user
gh skill install nickkjj/career-skill-kit --all --agent antigravity --scope user
gh skill install nickkjj/career-skill-kit --all --agent codex --scope user
```

Se sua versão do CLI não reconhecer o destino Antigravity, use a instalação por ZIP descrita abaixo. Para instalar uma skill só, substitua `--all` pelo nome, por exemplo `carreira-curriculo`. Não use `--allow-hidden-dirs`: a fonte canônica é skills/.

Abra uma nova sessão em qualquer pasta e invoque a skill.

| Agente | Exemplo | Diretório pessoal padrão |
|---|---|---|
| Claude Code | /carreira-curriculo | ~/.claude/skills |
| Codex | $carreira-curriculo | ~/.agents/skills |
| Antigravity | Execute carreira-curriculo | ~/.gemini/config/skills |

### Alternativa sem Git ou GitHub CLI

Baixe [o ZIP](https://github.com/nickkjj/career-skill-kit/archive/refs/heads/main.zip) estando conectado e extraia. Execute `python install.py all` (ou os atalhos Windows/Linux/macOS). O padrão agora é instalação global no perfil do usuário, sem clonar nem manter o ZIP. Os arquivos de skills incluem suas próprias regras comuns.

`python install.py claude`, `python install.py codex` ou `python install.py antigravity` instala somente no agente escolhido. Use `--dry-run` para conferir destinos e `--update` para substituir apenas SKILL.md divergentes. Nenhum arquivo de configuração global é alterado.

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

A pasta skills/ é a fonte canônica. Com Python 3.9+, execute:

```sh
python install.py all
python install.py claude --update
python install.py codex --dry-run
```

No Windows, instalar-windows.bat; no Linux/macOS, sh instalar-linux-macos.sh. O instalador não acessa a rede; o padrão é escopo global. Use --scope project para sincronizar as cópias no workspace. O padrão preserva arquivos divergentes; --update substitui somente as cópias de SKILL.md.

## Uso sem instalar

Anexe o SKILL.md desejado à conversa. Para Claude Web, compacte individualmente a pasta da skill (incluindo SKILL.md) e importe pela interface de habilidades, quando disponível.

## Privacidade

Não coloque dados reais no repositório compartilhado, mesmo privado. Forneça os dados na conversa de sua própria conta, somente quando necessário. Os modelos em templates/ são vazios. As pastas private/, state/ e outputs/ são ignoradas pelo Git, mas isso não protege dados já versionados: revise git status e git diff --cached antes de qualquer commit. Não publique materiais de terceiros sem autorização.

As skills são procedimentos, não serviços autônomos: nenhuma candidatura, contato, agendamento ou monitoramento é executado automaticamente. A disponibilidade de recursos varia por agente.
