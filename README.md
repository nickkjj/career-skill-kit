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

## Como usar: sua mentoria de carreira

O kit foi pensado para funcionar como uma mentoria contínua, não apenas como um conjunto de ferramentas para escrever currículos. Depois de instalar as skills, você pode conversar naturalmente com o agente, sem decorar os nomes de cada habilidade.

### 1. Comece enviando seu currículo

Anexe seu currículo (ou cole o conteúdo na conversa) e envie o seguinte prompt:

> Quero que você seja meu mentor de carreira e utilize as skills do Career Skill Kit ao longo do nosso acompanhamento.
>
> Analise meu currículo e me ajude a entender meu momento profissional, minhas competências comprováveis, meus diferenciais e minhas lacunas. Faça perguntas quando precisar entender melhor minhas experiências e objetivos.
>
> Pesquise o mercado atual, sugira os caminhos profissionais mais coerentes com meu perfil e encontre vagas reais ao meu alcance, considerando minha experiência, localização, idiomas e preferências. Diferencie as oportunidades às quais já posso me candidatar das que exigem preparação adicional.
>
> Para cada oportunidade que eu escolher, analise os requisitos, adapte meu currículo à vaga sem inventar experiências ou competências, e me ajude a preparar a candidatura e a entrevista.
>
> Com base nas lacunas identificadas, oriente meus estudos e projetos de portfólio de forma realista e adaptativa. Acompanhe meu progresso conforme eu trouxer novas informações e revise as prioridades quando necessário.
>
> Conduza esse processo por etapas, como uma mentoria. Comece pelo diagnóstico e me ajude a decidir o próximo passo, sem tentar resolver tudo de uma vez.

### 2. Entenda a jornada

| Etapa | O que a mentoria oferece |
|---|---|
| Diagnóstico profissional | Auditoria do currículo, experiências, competências, evidências e lacunas. |
| Posicionamento | Cargos-alvo, especializações possíveis, alternativas e prioridades considerando o mercado. |
| Busca de oportunidades | Vagas atuais, links, requisitos, compatibilidade, barreiras e prioridades. |
| Candidatura personalizada | Currículo-base e versões adaptadas a cada anúncio, cartas e mensagens, usando apenas fatos verificáveis. |
| Presença profissional | Sugestões para LinkedIn, networking e portfólio, incluindo GitHub quando relevante. |
| Preparação para entrevistas | Simulações, exercícios técnicos e respostas comportamentais com STAR. |
| Desenvolvimento | Estudos e projetos orientados pelas lacunas reais, com entregas verificáveis e carga compatível com sua disponibilidade. |
| Acompanhamento | Revisão de candidaturas, feedback, evolução das competências e próximos passos. |

As etapas não são rígidas: você pode se candidatar enquanto estuda, rever o posicionamento quando surgirem novas evidências e incorporar projetos concluídos ao currículo. A mentoria distingue requisitos impeditivos de lacunas que podem ser desenvolvidas durante a busca.

### 3. Continue conversando

Não é necessário executar uma skill manualmente para cada atividade. Exemplos de solicitações após o diagnóstico inicial:

| O que você precisa | Exemplo de mensagem |
|---|---|
| Descobrir oportunidades | “Encontre vagas recentes que façam sentido para meu perfil e explique quais devo priorizar e por quê.” |
| Avaliar um anúncio | “Encontrei esta vaga: [link]. Analise minha compatibilidade, os requisitos que atendo e as lacunas.” |
| Gerar um currículo específico | “Quero me candidatar a essa vaga. Gere uma versão do meu currículo focada nela, preservando meu histórico real e adaptando as palavras-chave para ATS.” |
| Preparar uma candidatura | “Ajude-me a escrever uma apresentação curta para o recrutador e uma carta de apresentação, se fizer sentido.” |
| Desenvolver competências | “Com base nas vagas que analisamos, qual habilidade devo desenvolver primeiro? Tenho uma hora disponível hoje.” |
| Construir portfólio | “Proponha um projeto que demonstre uma competência importante para meus cargos-alvo. Vamos evoluí-lo por pequenas entregas.” |
| Treinar entrevistas | “Simule uma entrevista para esta vaga, fazendo uma pergunta por vez e dando feedback sobre minhas respostas.” |
| Acompanhar evolução | “Revise meu progresso, as candidaturas que confirmei e minhas dificuldades. O que devo priorizar agora?” |

A cada sessão, informe o que mudou ou forneça um resumo da sessão anterior quando o agente não tiver acesso ao histórico. A pesquisa de vagas depende de acesso à internet e a geração de arquivos depende das ferramentas disponíveis. Nenhuma candidatura é enviada automaticamente.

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
