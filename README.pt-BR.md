# Career Agent Skills

[English](README.md) · Beta pública · Apache-2.0

Duas skills para encontrar vagas de React Native que aceitam profissionais no Brasil e preparar uma candidatura com experiência comprovada.

- [br-rn-job-hunt](skills/br-rn-job-hunt/SKILL.md) — “Busque vagas sênior de React Native remotas para o Brasil. Inclua as já abertas e separe as pendentes.”
- [resume-ats-beater](skills/resume-ats-beater/SKILL.md) — “Compare meu CV com a vaga. Reescreva apenas o resumo em inglês e indique quais requisitos ainda preciso comprovar.”

## Teste local

Com Git e Python 3.11 ou superior, execute os testes sem chaves ou pacotes adicionais.

```sh
git clone https://github.com/marcusviniciusf/career-agent-skills.git
cd career-agent-skills
python3 -B -m unittest discover -s skills/br-rn-job-hunt/tests
python3 -B examples/check.py
python3 -B skills/br-rn-job-hunt/scripts/review_jobs.py --input skills/br-rn-job-hunt/examples/review.json --history work/demo.json
```

O exemplo fictício traz um anúncio ativo e um formulário encerrado. A primeira execução imprime `baseline`. Em `work/demo.json`, a vaga fica pendente com as duas evidências. Ao repetir, aparece `repeated`. Para testar o currículo, use o [caso fictício](examples/resume.md).

## Instalação e busca

Para agentes que leem `~/.agents/skills`, copie para lá a pasta desejada de `skills/`, preservando nome e conteúdo. Compare versões antes de substituir uma instalação existente. Reabra o agente e peça a skill pelo nome. Também é possível abrir este repositório no agente e indicar o SKILL.md desejado.

1. Crie `work/`, copie [o modelo de fontes](skills/br-rn-job-hunt/examples/sources.json) para `work/sources.json` e troque a entrada manual fictícia por páginas confirmadas de Ashby, Lever ou Greenhouse. Veja o [guia de coleta](skills/br-rn-job-hunt/references/ats.md). Fontes manuais ficam sem consulta automática.
2. Execute `python3 skills/br-rn-job-hunt/scripts/collect_ats.py --sources work/sources.json --output work/snapshot.json`. Para descobrir pistas em portais públicos, execute `python3 skills/br-rn-job-hunt/scripts/discover_public.py --output work/discovery.json`. Respeite os termos e limites de cada fonte.
3. Confirme o anúncio e a elegibilidade na página oficial. Registre as observações no [formato de revisão](skills/br-rn-job-hunt/examples/review.json). O [histórico](skills/br-rn-job-hunt/references/monitoring.md) recebe observações revisadas. Dados brutos do coletor precisam dessa etapa intermediária.

Pesquisas no LinkedIn e X dependem de acesso web separado. Os scripts não fazem login nessas redes. Cobertura parcial exige ressalva. A instalação não agenda buscas, envia alertas ou faz candidaturas. Mantenha currículo, contatos, credenciais e históricos reais fora do Git. Confira o que seu agente envia ao provedor.

O módulo de currículo adapta o [trabalho de ft.ia.br](https://github.com/fabricioctelles/skills/tree/main/skills/resume-ats-beater). Consulte [créditos](NOTICE), [licença](LICENSE) e [guia de contribuição](AGENTS.md).
