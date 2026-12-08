---
title: Da construção à avaliação de artefatos de software
lang: pt-BR
---

# Da construção à avaliação de artefatos de software

**Rui de Quadros Ribeiro**  
Laboratório de Engenharia de Artefatos de Software (LEAS) · UNIPAMPA · 2026/2

O que uma pessoa precisa receber para conseguir usar um artefato de pesquisa e conferir seus resultados? Essa pergunta guiou meu trabalho ao longo do semestre. Estudei como documentar experimentos com participantes humanos, desenvolvi uma ferramenta de auditoria de chaves SSH e comparei os processos de avaliação de diferentes eventos. Nas últimas entregas, usei modelos de linguagem para investigar como as recomendações sobre um artefato se relacionam com as evidências obtidas na prática.

[Vídeo](#o-semestre-em-vídeo) · [Entregas](#entregas-da-disciplina)

## O semestre em vídeo

### Uma avaliadora, um relatório e uma chave desconhecida

Uma avaliadora abre o relatório do KeyAudit e encontra uma chave que ainda não conhece. O relatório também mostra que alguns alvos ficaram sem leitura. Para entender o que pode concluir, ela volta às instruções, roda a demonstração e confere a origem das evidências. A história acompanha esse percurso e mostra por que a documentação, as condições de execução e os critérios de avaliação fazem diferença.

> **Espaço reservado para o vídeo animado de até 3 minutos.**

<!-- Substituir o aviso acima pelo player incorporado ou pelo link do vídeo. -->

## Entregas da disciplina

### Tarefa 1 — Artefatos de pesquisa para experimentos com participantes humanos

Estudei e preparei uma apresentação sobre o artigo de Guevara-Vega e colaboradores (2024), que propõe uma estrutura para organizar artefatos de experimentos com participantes humanos. A apresentação mostrou como documentar elementos que influenciam os resultados, como as tarefas e instruções dadas aos participantes, os instrumentos de coleta e as rotinas de análise. Também discuti como a estrutura proposta relaciona esses materiais aos critérios dos selos da ACM.

[Apresentação da Tarefa 1 (PDF)](entregas/apresentacao_slides4all_tarefa1.pdf)

### Tarefa 2 — Avaliação de artefatos na RE 2025

Analisei as diretrizes da trilha de avaliação de artefatos da *IEEE International Requirements Engineering Conference* (RE 2025) e preparei uma apresentação sobre o percurso da submissão à decisão. O foco foi a diferença entre as evidências exigidas para os selos **Disponível** e **Reutilizável**. Também abordei a preservação do pacote, a documentação necessária para usar os materiais e o tratamento de casos como dados confidenciais e experimentos de longa duração.

[Apresentação da Tarefa 2 (PDF)](entregas/apresentacao_Slides4All_tarefa2.pdf)

### Tarefa 3 — KeyAudit e a auditoria de chaves SSH em Linux

Desenvolvi o KeyAudit para apoiar a revisão de chaves SSH autorizadas em contas locais Linux. A ferramenta compara as chaves públicas encontradas com uma lista de referência e registra quais são reconhecidas, quais precisam de revisão e quais alvos ficaram sem leitura. O projeto evoluiu de uma demonstração offline com dados fictícios para uma coleta remota via SSH, em modo somente leitura, testada em dois servidores Linux. Incluí a cobertura da coleta no relatório para indicar quais alvos foram efetivamente verificados.

[Repositório e demonstração offline](https://github.com/ruiribeirotk/keyaudit) · [Apresentação do KeyAudit (PDF)](entregas/keyaudit_slides4all/KeyAudit_Slides4All_Rui_10min.pdf)

### Tarefa 6 — Comparação dos processos de avaliação do SBSeg, ICSE e USENIX Security

Estudei as diretrizes de avaliação de artefatos do **SBSeg 2026**, do **ICSE 2026** e do **USENIX Security 2026**. Modelei os três processos em fluxogramas e preparei um relatório e uma apresentação comparativa. A comparação mostrou como cada evento organiza a participação dos autores e avaliadores, em que momento são solicitadas evidências e como essas evidências sustentam as decisões sobre os selos.

[Relatório comparativo (PDF)](entregas/t6-documento.pdf) · [Fluxogramas por evento](entregas/LEAS_fluxogramas_2026/indice.html)

### Tarefa 7 — Avaliação dos artefatos do AdminForge com três LLMs

Usei o mesmo prompt no **ChatGPT**, no **Copilot** e no **Claude** para avaliar os artefatos do AdminForge segundo os critérios do SBSeg 2026 para os selos de **Artefatos Funcionais (F)** e **Experimentos Reprodutíveis (R)**. Comparei os pareceres com a documentação, os scripts, as execuções e os selos concedidos pelo evento. Os três pareceres foram favoráveis aos dois selos na análise documental. A verificação prática teve alcances diferentes e ficou sem novas medições do benchmark de desempenho.

[Relatório da primeira rodada (PDF)](entregas/tarefa-7.pdf)

### Tarefa 8 — Segunda rodada de avaliação e comparação entre configurações

Repeti a avaliação com o mesmo prompt e alterei a versão do modelo, o esforço de inferência ou ambos, conforme a plataforma. Comparei os seis pareceres para verificar se essas mudanças afetavam as recomendações, as justificativas e a correspondência com as evidências do artefato, as execuções e os selos oficiais. As recomendações documentais permaneceram estáveis, enquanto a profundidade das verificações e as justificativas variaram. O benchmark seguiu sem novas medições. Com um parecer por configuração e diferenças entre ambientes, a comparação não permitiu isolar o efeito da versão ou do esforço de inferência.

[Relatório consolidado das duas rodadas (PDF)](entregas/tarefa-8.pdf)
