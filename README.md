# Career Skill Kit

## Instalação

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
