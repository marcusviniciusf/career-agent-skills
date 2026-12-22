# ![Career Agent Skills](docs/header.svg)

<p align="center">
  <a href="README.md">English</a> · <strong>Português</strong> &nbsp; · &nbsp; Markdown &nbsp; · &nbsp; <a href="LICENSE">Apache 2.0</a>
</p>
<p align="center">
  <a href="#início-rápido">Início rápido</a> &nbsp; · &nbsp; <a href="#busca">Busca</a> &nbsp; · &nbsp; <a href="#currículo">Currículo</a> &nbsp; · &nbsp; <a href="#mais-exemplos">Mais exemplos</a>
</p>

**Encontre vagas que respeitam seus critérios. Mostre como sua experiência atende aos requisitos.**

Uma skill reúne instruções que seu agente de IA pode seguir. Escolha uma das pastas abaixo ou use as duas na mesma conversa. As skills dispensam terminal, Python e chaves de API próprias.

| Skill | O que informar | O que pedir |
|---|---|---|
| [`job-hunt`](skills/job-hunt/SKILL.md) | Cargo, local e critérios obrigatórios | Links verificados, dúvidas e motivos para descartar uma vaga |
| [`resume-ats-beater`](skills/resume-ats-beater/SKILL.md) | Anúncio e trecho do currículo ou LinkedIn | Evidências por requisito e uma versão revisada do texto |

## Início rápido

Instale as duas skills globalmente com o [Skills CLI](https://skills.sh/docs/cli). Requer Node.js e npm.

```sh
npx skills add marcusviniciusf/career-agent-skills -g
```

Para instalar apenas uma skill, indique o nome. Troque `job-hunt` por `resume-ats-beater` para instalar a skill de currículo.

```sh
npx skills add marcusviniciusf/career-agent-skills --skill job-hunt -g
```

### Instalação manual

1. **Baixe** o [arquivo ZIP](https://github.com/marcusviniciusf/career-agent-skills/archive/refs/heads/main.zip) e descompacte-o.
2. **Abra** a pasta em um agente que lê arquivos locais. Indique `skills/job-hunt/SKILL.md` ou `skills/resume-ats-beater/SKILL.md`.
3. **Copie** um pedido abaixo. A busca atual requer acesso à internet. O exemplo de currículo usa apenas o texto fornecido. Você pode pedir a análise em português e o currículo em inglês.

<details>
<summary><strong>Instalação permanente</strong></summary>

Se o agente lê `~/.agents/skills/`, copie para lá a pasta completa de cada skill desejada. Outros clientes podem usar outro diretório. Preserve `references/` e compare os arquivos existentes antes de substituí-los.

```text
~/.agents/skills/
├── job-hunt/
│   ├── SKILL.md
│   └── references/
└── resume-ats-beater/
    ├── SKILL.md
    └── references/
```

</details>

## Busca

Comece com um critério que muda sua decisão. Neste exemplo, a palavra “híbrido” deixa uma dúvida importante.

```text
Use job-hunt. Procure vagas de analista financeiro em Lisboa.
Posso ir ao escritório até dois dias por semana. Inclua vagas antigas
que ainda aceitam candidaturas. Confira a página de cada empresa.
Mostre link oficial, dias presenciais, salário divulgado e dúvidas.
Indique quais fontes você não conseguiu consultar.
```

**Exemplo de triagem com anúncios fictícios**

| Trecho do anúncio | Decisão | Motivo |
|---|---|---|
| “Lisboa, presencial às terças e quintas” | **Priorizar** | Dois dias e inscrições abertas. |
| “Híbrido em Lisboa” | **Confirmar** | Falta confirmar a frequência. |
| “Quatro dias no escritório de Lisboa” | **Descartar** | Excede o limite informado. |

> [!TIP]
> Para repetir a pesquisa, cole a tabela anterior e peça vagas novas na busca, alteradas, ainda abertas, encerradas e não verificadas. Se uma página estiver bloqueada, o status continua sem confirmação.

## Currículo

Continue com uma das vagas selecionadas ou use este caso fictício. A ausência de uma palavra-chave no currículo, por si só, não comprova falta de experiência.

```text
Use resume-ats-beater. Compare estes três trechos.
Reescreva apenas o item do CV em inglês. Deixe as dúvidas fora do texto.

Vaga — Analista financeiro. Relatórios mensais, Excel e Power BI.
CV — Example Labs, 2022–2024. Ajudei a preparar relatórios mensais
de vendas em Excel para gerentes regionais.
LinkedIn — Example Labs, 2023–2024.
```

**Sugestão para o currículo**

> Helped prepare monthly sales reports in Excel for regional managers.

**Comprovado** — Excel e relatórios mensais. **A confirmar** — uso de Power BI e início em 2022 ou 2023. A frase preserva a participação na entrega sem atribuir liderança. [Experimente o caso de engenharia mobile](examples/resume.md).

## Mais exemplos

<details>
<summary><strong>Encontre plantões de enfermagem em Recife</strong></summary>

```text
Use job-hunt. Encontre vagas presenciais para enfermeiros em Recife.
Destaque os turnos e os registros profissionais exigidos.
```

</details>

<details>
<summary><strong>Confira se uma vaga remota aceita sua localização</strong></summary>

```text
Use job-hunt. Procure vagas remotas de Product Designer para quem
mora no Canadá. Cite o trecho sobre localização. Separe contratos temporários.
```

</details>

<details>
<summary><strong>Busque vagas React Native com pagamento em dólar</strong></summary>

```text
Use job-hunt. Moro no Brasil e busco vagas remotas de Senior React Native.
Confira a elegibilidade e separe pagamento em USD confirmado de salário não divulgado.
```

</details>

<details>
<summary><strong>Use as duas skills na mesma candidatura</strong></summary>

```text
Use job-hunt para rever a primeira vaga da minha lista.
Se ainda estiver aberta, use resume-ats-beater com o CV anexo.
Relacione requisitos aos projetos e escreva meu resumo em inglês.
```

</details>

<details>
<summary><strong>Revise a headline do LinkedIn</strong></summary>

```text
Use resume-ats-beater. Com base nas experiências abaixo, proponha duas
headlines de marketing, uma para aquisição e outra para retenção.
Justifique cada sugestão e preserve meus cargos anteriores.
```

</details>

## Privacidade e limites

Remova dados de contato e informações confidenciais antes de compartilhar. Confira quais arquivos o agente pode ler. Você decide sobre candidaturas, edições no perfil e agendamentos. As skills não garantem nota em sistemas de triagem ou entrevista.

**Quer coletar em lote ou guardar o histórico em disco?** Conheça o [Job Hunt Engine](https://github.com/marcusviniciusf/job-hunt-engine), projeto opcional em Python.

---

Skill de currículo adaptada de [ft.ia.br](https://github.com/fabricioctelles/skills/tree/77a2bb55dcf9e3f7ddc2a2388f27cfd963107da3/skills/resume-ats-beater) · [Créditos](NOTICE) · [Contribuição](AGENTS.md) · [CI](https://github.com/marcusviniciusf/career-agent-skills/actions)
