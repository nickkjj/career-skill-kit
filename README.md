# Career Skill Kit — v1.4 compartilhável

15 skills genéricas em português para Claude Code, Google Antigravity e Codex. Nenhum perfil profissional real, currículo, histórico pessoal ou candidatura acompanha este kit.

## Instalação

Utilize o [Skills CLI](https://github.com/vercel-labs/skills), da Vercel. Requisitos: Node.js 22.20+ (com npx), Git disponível no sistema e conexão à internet. Com o repositório público, não é necessário login, download manual ou clonagem manual.

```bash
npx skills add nickkjj/career-skill-kit -g
```

Selecione as skills e os agentes no menu interativo. A opção `-g` disponibiliza as skills em todos os projetos.

### Instalar as 15 skills em Claude Code, Antigravity e Codex

```bash
npx skills add nickkjj/career-skill-kit -g --skill "*" -a claude-code -a antigravity -a codex
```

### Instalar em um único agente

```bash
npx skills add nickkjj/career-skill-kit -g --skill "*" -a claude-code
npx skills add nickkjj/career-skill-kit -g --skill "*" -a antigravity
npx skills add nickkjj/career-skill-kit -g --skill "*" -a codex
```

### Instalar uma única skill

```bash
npx skills add nickkjj/career-skill-kit -g --skill carreira-curriculo
```

Após a instalação, abra uma nova sessão do agente. Exemplos de invocação:

| Agente | Exemplo |
|---|---|
| Claude Code | /carreira-curriculo |
| Codex | $carreira-curriculo |
| Antigravity | Execute a skill carreira-curriculo |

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

## Gerenciar as skills

```bash
# Listar as skills disponíveis no repositório
npx skills add nickkjj/career-skill-kit --list

# Listar skills globais instaladas
npx skills list -g

# Verificar atualizações
npx skills check

# Atualizar apenas as skills deste kit
npx skills update -g --source nickkjj/career-skill-kit

# Remover as skills deste kit
npx skills remove -g nickkjj/career-skill-kit
```

## Estrutura

A fonte única é `skills/<nome>/SKILL.md`, seguindo a [especificação Agent Skills](https://agentskills.io/). O CLI cria as instalações nos diretórios dos agentes selecionados. Não é necessário manter cópias específicas por plataforma ou instaladores próprios.

## Uso sem instalar

Anexe o SKILL.md desejado à conversa. Para Claude Web, compacte individualmente a pasta da skill (incluindo SKILL.md) e importe pela interface de habilidades, quando disponível.

## Privacidade

Não coloque dados reais no repositório compartilhado, mesmo privado. Forneça os dados na conversa de sua própria conta, somente quando necessário. Os modelos em templates/ são vazios. As pastas private/, state/ e outputs/ são ignoradas pelo Git, mas isso não protege dados já versionados: revise git status e git diff --cached antes de qualquer commit. Não publique materiais de terceiros sem autorização.

As skills são procedimentos, não serviços autônomos: nenhuma candidatura, contato, agendamento ou monitoramento é executado automaticamente. A disponibilidade de recursos varia por agente.
