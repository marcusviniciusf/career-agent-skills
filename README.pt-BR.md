# Career Agent Skills

**Português** · [English](README.md) · [Verificações](https://github.com/marcusviniciusf/career-agent-skills/actions) · [Apache-2.0](LICENSE)

**Encontre vagas remotas de React Native abertas a quem mora no Brasil. Use o anúncio verificado para adaptar seu currículo.**

Duas skills independentes em Markdown. Use qualquer uma em um agente compatível, sem Python, terminal ou serviço adicional. Você pode pedir a análise em português e o currículo em inglês.

| Quero… | Skill | O que recebo |
|---|---|---|
| Encontrar e verificar vagas | [br-rn-job-hunt](skills/br-rn-job-hunt/SKILL.md) | Links oficiais, regiões aceitas, salário com fonte e limites da busca |
| Adaptar meu currículo ou LinkedIn | [resume-ats-beater](skills/resume-ats-beater/SKILL.md) | Requisitos comparados com a experiência, pendências e sugestões de texto |

## Comece sem terminal

1. No GitHub, selecione **Code → Download ZIP** e descompacte o arquivo.
2. Abra a pasta extraída em um agente com acesso a arquivos. Para instalar de forma permanente, copie a pasta desejada de `skills/` para o diretório de skills do seu agente, como `~/.agents/skills/` em clientes compatíveis. Mantenha as referências juntas e compare versões antes de substituir arquivos.
3. Cole um dos pedidos abaixo. Se o agente não reconhecer a skill, indique o arquivo `SKILL.md` correspondente. A busca atual exige acesso à web. Para experimentar a revisão de currículo, basta o texto do segundo exemplo.

## 1. Busque vagas abertas, inclusive as mais antigas

```text
Use br-rn-job-hunt. Moro no Brasil e busco vagas remotas de Senior React Native.
Inclua todas as vagas abertas que conseguir verificar, inclusive as já vistas.
Pesquise em carreiras oficiais, LinkedIn Jobs, posts públicos do LinkedIn e X e portais remotos.
Para cada vaga, mostre o link oficial, o trecho que inclui o Brasil e a faixa salarial aplicável.
Separe localização incerta e vagas adjacentes. Informe quais canais ficaram bloqueados.
```

**Como funciona a decisão · exemplos fictícios**

| Anúncio | Decisão | Motivo |
|---|---|---|
| Senior React Native · Remote in Brazil | Priorizar | Brasil explícito e candidaturas abertas. |
| Senior React Native · Remote | Confirmar localização | O anúncio não informa a região de contratação. |
| Senior Mobile · LATAM · Swift only | Vaga adjacente | O trabalho exige desenvolvimento iOS nativo. |
| Senior React Native · Worldwide · US residents only | Descartar | A exigência de residência nos EUA prevalece. |

## 2. Adapte o currículo com base em evidências

Experimente este caso fictício. Depois substitua os dados pelo anúncio verificado e por um trecho do currículo sem informações pessoais.

```text
Use resume-ats-beater. Compare a vaga, o CV e o trecho do LinkedIn.
Explique em português e reescreva apenas o item do CV em inglês.
Liste as dúvidas fora do texto final.

Vaga — Remota no Brasil. Exige React Native, Swift e quatro anos em mobile.
CV — Example Labs, Mobile Engineer, 2022–2024. Participei da sincronização
offline de um app de entregas em React Native.
LinkedIn — Example Labs, Mobile Developer, 2023–2024.
```

**Sugestão para o CV**

> Contributed to offline synchronization for a React Native delivery app.

Há evidência de React Native. Swift e quatro anos em mobile ainda precisam de comprovação. Confirme o ano de início antes de alinhar os perfis. Veja o [roteiro de avaliação](examples/resume.md).

## 3. Continue a conversa

**Da lista de vagas à candidatura**

```text
Pegue a primeira vaga verificada da busca e use resume-ats-beater com o CV anexo.
Relacione requisitos obrigatórios aos meus projetos. Priorize três mudanças
e reescreva o resumo em inglês. Deixe afirmações sem comprovação de fora.
Não envie a candidatura.
```

**Revise a busca de ontem**

```text
Use br-rn-job-hunt com a lista de ontem abaixo. Confira os links oficiais.
Separe vagas novas na busca, ainda abertas, alteradas, encerradas e não verificadas.
Uma página bloqueada não comprova encerramento. Gere uma tabela para reutilizar amanhã.
```

**Melhore a headline do LinkedIn**

```text
Use resume-ats-beater. A partir das experiências abaixo, proponha duas headlines
em inglês para uma posição sênior mobile. Foque uma em produto e outra em releases.
Mostre o que sustenta cada termo. Preserve os cargos históricos.
```

## O que depende de você

- A busca cobre as fontes acessíveis. Bloqueios e pesquisas parciais deixam lacunas. Guarde a lista anterior para comparações se o agente não tiver memória.
- Remova dados pessoais antes de compartilhar exemplos. As skills não publicam perfis, enviam candidaturas ou criam agendamentos. Não há garantia de nota em ATS ou entrevista.
- Para coletar vagas em lote de Ashby, Greenhouse e Lever ou guardar um histórico local, veja o [Job Hunt Engine](https://github.com/marcusviniciusf/job-hunt-engine). É um projeto Python separado e opcional.

---

A skill de currículo adapta [ft.ia.br](https://github.com/fabricioctelles/skills/tree/77a2bb55dcf9e3f7ddc2a2388f27cfd963107da3/skills/resume-ats-beater) · [Créditos](NOTICE) · [Guia de contribuição](AGENTS.md)
