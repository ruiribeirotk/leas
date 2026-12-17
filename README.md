---
title: Da construção à avaliação de artefatos de software
lang: pt-BR
permalink: /
---

# Da construção à avaliação de artefatos de software

**Rui de Quadros Ribeiro**  
Laboratório de Engenharia de Artefatos de Software (LEAS) · UNIPAMPA · 2026/2

O que uma pessoa precisa receber para conseguir usar um artefato de pesquisa e conferir seus resultados? Essa pergunta guiou meu trabalho ao longo do semestre. Estudei como documentar experimentos com participantes humanos, desenvolvi uma ferramenta de auditoria de chaves SSH e comparei os processos de avaliação de diferentes eventos. Nas últimas entregas, usei modelos de linguagem para investigar como as recomendações sobre um artefato se relacionam com as evidências obtidas na prática.

[Vídeo](#o-semestre-em-vídeo) · [Entregas](#entregas-da-disciplina)

## O semestre em vídeo

<video src="https://github.com/user-attachments/assets/bcee8b35-fa12-40d5-a2aa-b2496aae1d7c" controls playsinline preload="metadata" width="100%" aria-label="Vídeo do semestre de LEAS"></video>

## Entregas da disciplina

### Artefatos de pesquisa para experimentos com participantes humanos

Estudei e preparei uma apresentação sobre o artigo de Guevara-Vega e colaboradores (2024), que propõe uma estrutura para organizar artefatos de experimentos com participantes humanos. A apresentação mostrou como documentar elementos que influenciam os resultados, como as tarefas e instruções dadas aos participantes, os instrumentos de coleta e as rotinas de análise. Também discuti como a estrutura proposta relaciona esses materiais aos critérios dos selos da ACM.

[Apresentação (PDF)](entregas/apresentacao_slides4all_tarefa1.pdf)

### Avaliação de artefatos na RE 2025

Analisei as diretrizes da trilha de avaliação de artefatos da *IEEE International Requirements Engineering Conference* (RE 2025) e preparei uma apresentação sobre o percurso da submissão à decisão. O foco foi a diferença entre as evidências exigidas para os selos **Disponível** e **Reutilizável**. Também abordei a preservação do pacote, a documentação necessária para usar os materiais e o tratamento de casos como dados confidenciais e experimentos de longa duração.

[Apresentação (PDF)](entregas/apresentacao_Slides4All_tarefa2.pdf)

### KeyAudit e a auditoria de chaves SSH em Linux

Desenvolvi o KeyAudit para apoiar a revisão de chaves SSH autorizadas em contas locais Linux. A ferramenta compara as chaves públicas encontradas com uma lista de referência e registra quais são reconhecidas, quais precisam de revisão e quais alvos ficaram sem leitura. O projeto evoluiu de uma demonstração offline com dados fictícios para uma coleta remota via SSH, em modo somente leitura, testada em dois servidores Linux. Incluí a cobertura da coleta no relatório para indicar quais alvos foram efetivamente verificados.

[Repositório e demonstração offline](https://github.com/ruiribeirotk/keyaudit) · [Apresentação do KeyAudit (PDF)](entregas/keyaudit_slides4all/KeyAudit_Slides4All_Rui_10min.pdf) · [Música KeyAudit - De Quem É Essa Chave? (MP3)](entregas/keyaudit_slides4all/keyaudit-de-quem-eh-essa-chave.mp3) · [Letra Música KeyAudit - De Quem É Essa Chave? (TXT)](entregas/keyaudit_slides4all/keyaudit-de-quem-eh-essa-chave-letra.txt) · [Estilo Música KeyAudit - De Quem É Essa Chave? (TXT)](entregas/keyaudit_slides4all/keyaudit-de-quem-eh-essa-chave-estilo.txt)

### Refinamento das apresentações da disciplina

Revisei as apresentações sobre artefatos de pesquisa para experimentos com participantes humanos, avaliação de artefatos na RE 2025 e o projeto KeyAudit com base nas recomendações do Slides4All. A revisão teve como foco a clareza da sequência de ideias, a legibilidade dos slides e a concisão dos textos.

As versões revisadas já estão disponíveis nos links de cada entrega nesta página.

[Orientações do Slides4All](https://slides4all.github.io/pt/)

- [Apresentação Tarefa 1](https://ruiribeirotk.github.io/leas/entregas/apresentacao_slides4all_tarefa1.pdf)
- [Apresentação Tarefa 2](https://ruiribeirotk.github.io/leas/entregas/apresentacao_Slides4All_tarefa2.pdf)
- [Apresentação Tarefa 3](https://ruiribeirotk.github.io/leas/entregas/keyaudit_slides4all/KeyAudit_Slides4All_Rui_10min.pdf)

### Avaliação dos artefatos do KeyAudit com três LLMs

Usei o mesmo prompt da avaliação do AdminForge para avaliar os artefatos do KeyAudit com **ChatGPT GPT-6.3 Astra Leve**, **Claude Haiku 5.5 Médio** e **Copilot GPT-6 Reasoning Rápido**. Apliquei os critérios do SBSeg 2026 para os selos de **Artefatos Funcionais (F)** e **Experimentos Reprodutíveis (R)**. Comparei os pareceres com a documentação do projeto e com uma execução independente da demonstração offline. O ChatGPT e o Claude executaram a demonstração e recomendaram o selo F para a funcionalidade verificada. O Copilot manteve a recomendação de F pendente após um bloqueio de acesso ao código. As três avaliações consideraram as evidências insuficientes para recomendar o selo R.

[Relatório comparativo da avaliação do KeyAudit (PDF)](entregas/analise_comparativa_keyaudit_sbseg2026.pdf)

### Comparação dos processos de avaliação do SBSeg, ICSE e USENIX Security

Estudei as diretrizes de avaliação de artefatos do **SBSeg 2026**, do **ICSE 2026** e do **USENIX Security 2026**. Modelei os três processos em fluxogramas e preparei um relatório e uma apresentação comparativa. A comparação mostrou como cada evento organiza a participação dos autores e avaliadores, em que momento são solicitadas evidências e como essas evidências sustentam as decisões sobre os selos.

[Relatório comparativo (PDF)](entregas/t6-documento.pdf) · [Fluxogramas por evento](entregas/LEAS_fluxogramas_2026/indice.html)

### Avaliação dos artefatos do AdminForge com três LLMs

Usei o mesmo prompt no **ChatGPT** (GPT-6.2 Sol, esforço médio), no **Copilot** (GPT-5 chat model, esforço não registrado) e no **Claude** (Sonnet 5.5, esforço médio) para avaliar os artefatos do AdminForge segundo os critérios do SBSeg 2026 para os selos de **Artefatos Funcionais (F)** e **Experimentos Reprodutíveis (R)**. Comparei os pareceres com a documentação, os scripts, as execuções e os selos concedidos pelo evento. Os três pareceres foram favoráveis aos dois selos na análise documental. A verificação prática teve alcances diferentes e ficou sem novas medições do benchmark de desempenho.

[Relatório da primeira rodada (PDF)](entregas/tarefa-7.pdf)

### Segunda rodada de avaliação e comparação entre configurações

Repeti a avaliação com o mesmo prompt usando **ChatGPT** (GPT-6.2 Astra, esforço médio), **Copilot** (GPT-5.6, esforço alto) e **Claude** (Opus 5.5, esforço médio). Comparei os seis pareceres para verificar se essas mudanças afetavam as recomendações, as justificativas e a correspondência com as evidências do artefato, as execuções e os selos oficiais. As recomendações documentais permaneceram estáveis, enquanto a profundidade das verificações e as justificativas variaram. O benchmark seguiu sem novas medições. Com um parecer por configuração e diferenças entre ambientes, a comparação não permitiu isolar o efeito da versão ou do esforço de inferência.

[Relatório consolidado das duas rodadas (PDF)](entregas/tarefa-8.pdf)

### Criação e publicação do site de entregas

Criei e publiquei este site no **GitHub Pages** para reunir os trabalhos desenvolvidos ao longo do semestre. Organizei as entregas com descrições e links para as apresentações, os relatórios e os demais artefatos. Também incorporei um vídeo que resume o percurso da disciplina e as principais decisões tomadas durante o desenvolvimento e a avaliação dos trabalhos.

[Repositório](https://github.com/ruiribeirotk/leas)
