# Career Skill Kit — v1.1 compartilhável

15 skills genéricas em português para Claude Code, Google Antigravity e Codex. Nenhum perfil profissional real, currículo, histórico pessoal ou candidatura acompanha este kit.

## Instalação rápida

Clone o repositório (é necessário acesso se privado):

```sh
git clone https://github.com/nickkjj/career-skill-kit.git
cd career-skill-kit
```

Abra esta pasta no agente e inicie uma sessão nova. As skills já estão nas pastas de projeto: Claude Code em .claude/skills e Codex/Antigravity em .agents/skills.

| Agente | Exemplo |
|---|---|
| Claude Code | /carreira-curriculo |
| Codex | $carreira-curriculo |
| Antigravity | Execute a skill carreira-curriculo |

Se a interface não reconhecer a invocação, peça ao agente para ler AGENTS.md e skills/carreira-curriculo/SKILL.md. Qualquer IA que aceite arquivos Markdown pode executar as instruções manualmente.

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

No Windows, instalar-windows.bat; no Linux/macOS, sh instalar-linux-macos.sh. O instalador não acessa a rede e não instala globalmente. Antigravity e Codex compartilham o destino. O padrão preserva arquivos divergentes; --update substitui somente as cópias de SKILL.md.

## Uso sem instalar

Anexe AGENTS.md e o SKILL.md desejado à conversa. Para Claude Web, compacte individualmente a pasta da skill (incluindo SKILL.md) e importe pela interface de habilidades, quando disponível.

## Privacidade

Não coloque dados reais no repositório compartilhado, mesmo privado. Forneça os dados na conversa de sua própria conta, somente quando necessário. Os modelos em templates/ são vazios. As pastas private/, state/ e outputs/ são ignoradas pelo Git, mas isso não protege dados já versionados: revise git status e git diff --cached antes de qualquer commit. Não publique materiais de terceiros sem autorização.

As skills são procedimentos, não serviços autônomos: nenhuma candidatura, contato, agendamento ou monitoramento é executado automaticamente. A disponibilidade de recursos varia por agente.
