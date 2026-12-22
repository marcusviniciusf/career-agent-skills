---
name: br-rn-job-hunt
description: Descobre e coleta vagas diretamente de ATS e carreiras oficiais, ranqueia e acompanha oportunidades remotas React Native e senior mobile para residentes no Brasil. Use para busca pontual ou monitoramento de vagas RN/mobile; não para reescrever currículos.
metadata:
  author: marcusviniciusf
  version: "2.1"
  date: 2026-12-21
  language: pt-BR
---

# BR RN Job Hunt

Resolva os caminhos `scripts/`, `examples/` e `references/` a partir da pasta desta skill. Grave os arquivos de trabalho fora dela, em um diretório privado escolhido para a busca.

Produzir uma lista rastreável de vagas compatíveis com trabalho remoto a partir do Brasil. Elegibilidade se refere às restrições anunciadas; não garante contratação nem aprovação do candidato.

## Escopo

- Reutilize preferências explícitas da conversa: senioridade, stack, remuneração mínima, contrato, inglês, setor e fuso. Pergunte apenas quando a informação ausente mudar a seleção; avance com o que já estiver definido.
- Sem outras preferências, busque Senior React Native remoto do Brasil. Explique essa premissa brevemente.
- Separe RN de vagas adjacentes (iOS/Android nativo, plataforma, qualidade/infraestrutura mobile, Flutter, gestão). Numa busca ampla, mostre também as adjacentes relevantes e verificadas para Brasil, em seção própria com o motivo de não entrarem na lista RN; não trate React web como React Native nem infira experiência do candidato. Se o usuário pedir exclusivamente RN, respeite esse limite.
- Este fluxo pesquisa e recomenda prioridades. Não envia candidaturas ou mensagens, nem altera CV, perfil ou esta skill durante uma busca.

## Alcance da execução

- Trate “rode/teste a skill” ou “procure vagas” como **busca ampla no escopo pedido**, salvo se o usuário limitar explicitamente o teste a um coletor, board ou conjunto de fontes. Um teste técnico de feeds prova apenas que aqueles feeds funcionam; não substitui uma busca de vagas.
- Numa busca ampla, faça uma rodada de descoberta em carreiras/ATS oficiais, vagas e posts públicos do LinkedIn, posts públicos do X e portais de trabalho remoto relevantes. Use estes canais secundários para descobrir empresas e anúncios; confirme cada candidata na fonte oficial. Se um canal estiver inacessível, registre a tentativa e continue pelos demais, sem presumir ausência de vagas.
- Antes de concluir, registre por canal **consultado, bloqueado ou não consultado**, com consulta/URL ou motivo, novos boards encontrados e candidatas levadas à verificação. Não chame um catálogo inicial de empresas de cobertura do mercado. Se a execução ficar limitada a poucos boards, rotule o resultado como teste parcial já na abertura e na conclusão.

## Descoberta e coleta

Numa busca ampla, use o [coletor de pistas públicas](scripts/discover_public.py) e o [roteiro de descoberta por canal](references/discovery.md). O snapshot de pistas complementa a coleta oficial. Registre LinkedIn Jobs, posts do LinkedIn e X separadamente, inclusive quando só a busca indexada funcionar.

### Consultorias e staffing (pistas opcionais)

Consultorias e staffing são pistas opcionais de descoberta, não uma lista de cobertura obrigatória. Descubra empresas pelos mesmos canais usados para qualquer empregador e confirme cada vaga na fonte oficial. Não infira elegibilidade geográfica pelo país da empresa, tipo de consultoria ou exemplos abaixo: avalie a localização e as restrições de cada anúncio.

Não use lista fixa de consultorias como checklist nem trate perfil de cliente, país ou modelo remoto da empresa como elegibilidade. Verifique cliente/projeto e condições de cada vaga; identifique banco de talentos e marketplace sem apresentá-los como requisição direta.

1. Faça buscas atuais por combinações de React Native, mobile, senior, Brazil/Brasil, LATAM e worldwide. Procure também na descrição: títulos como Software Engineer podem esconder vagas RN. Numa busca ampla, faça uma passada separada por títulos e descrições genéricos de mobile em português e inglês (por exemplo, Mobile Software Engineer, iOS/Android, mobile platform, SDK, developer experience e quality engineering), sem exigir que RN apareça. Verifique as candidatas dessa passada na carreira oficial e classifique as sem RN como adjacentes, não como RN.
2. Descubra empresas e carreiras oficiais por buscas direcionadas, LinkedIn, X e portais remotos relevantes. Reuse o catálogo local quando existir; confirme board e associação antes de adicionar, preserve entradas anteriores e atualize URL/identificador quando a empresa mudar de ATS. Não derive o identificador apenas do nome da empresa. Registre fonte de evidência e data de inclusão; revalide periodicamente.
3. Colete anúncios diretamente dos boards oficiais. Para lotes Ashby, Greenhouse e Lever, use [o coletor ATS](scripts/collect_ats.py) conforme [referências ATS](references/ats.md); rn_candidate é compatibilidade legada e triage_level orienta a triagem, sem decidir elegibilidade nem aderência. O coletor consulta boards cadastrados; não descobre empresas novas. Para carreiras oficiais fora desses ATS, registre uma entrada mode: manual com URL de carreira e, se disponível, link do anúncio. Essa fonte aparece como não consultada pelo coletor; consulte-a manualmente e registre o resultado da execução em separado. Um catálogo registrado não é cobertura consultada. LinkedIn, X e portais remotos são canais de descoberta, nunca dependência obrigatória nem prova de vaga ativa. Empresas e slugs antigos são pistas, nunca evidência de contratação atual. Não mantenha exclusões permanentes por empresa.
4. Leia descrição, localidades secundárias, requisitos, contrato e restrições na fonte oficial. Verifique também perguntas obrigatórias do formulário público que possam revelar requisitos adicionais, sem inserir dados do candidato. Quando um board exigir login ou bloquear a API, tente a carreira oficial acessível e registre a lacuna; não alegue cobertura completa.
5. Elimine duplicatas pelo ATS + empresa + ID; na ausência de ID, use URL canônica e título/localidade. Una espelhos da mesma requisição, preservando condições regionais distintas.

Para cada candidata, retenha empresa, título, ID/URL oficial, URL de candidatura, stack, senioridade, contrato, localização, trecho que sustenta elegibilidade, restrições, remuneração com fonte e data/hora da consulta. Diferencie data de publicação, atualização e verificação. Não invente datas ausentes.

Registre falhas de acesso como cobertura incompleta. Em timeout/429/5xx, faça no máximo duas novas tentativas, respeitando Retry-After; depois use outra fonte pública ou marque pendente. Em login/CAPTCHA/403, não insista: procure a carreira oficial acessível. Erro, JSON inválido, registros descartados ou resposta inesperada não equivalem a zero vagas. Status partial preserva registros válidos, mas ausência no snapshot parcial nunca encerra vaga; fonte manual não consultada também não é zero.

## Verificação: três decisões separadas

### Status do anúncio

- **Ativa verificada:** consta no feed oficial atual ou tem página oficial específica com descrição e candidatura disponível, sem aviso de encerramento. Havendo conflito com página/formulário encerrado, não classifique como ativa até resolver.
- **Encerrada:** aviso oficial explícito, prazo expirado ou remoção confirmada da requisição no board correto e completo, com link individual indisponível/encerrado.
- **Não verificada:** só há agregador, snippet, post recente, página inacessível ou evidência conflitante.

HTTP 200 isolado não basta: pode ser página genérica, redirecionamento ou aviso de encerramento. Idade do anúncio não prova encerramento. Presença online comprova publicação, não intenção real de contratar; não prometa eliminar vagas-fantasma.

### Elegibilidade Brasil

- **Confirmada pelo anúncio:** Brasil explícito, LATAM/Latin America ou worldwide/global/anywhere, sem restrição conflitante. Preserve a redação da fonte e informe se o Brasil é explícito ou coberto pela região.
- **Pendente:** apenas “remote”, “Americas” ambíguo, país ausente, lista de países conflitante ou condições de contratação não esclarecidas.
- **Incompatível:** residência/autorização exigida em outro país, exclusão do Brasil, presencial/híbrido incompatível ou requisito geográfico não atendido.

Fuso e residência são critérios distintos: trabalhar em horário dos EUA não exige morar nos EUA. Avalie sobreposição solicitada com America/Sao_Paulo e mudanças sazonais quando necessário. Um seletor genérico com “Brazil” no formulário não comprova contratação no país. Restrições específicas prevalecem sobre slogans como “remote-first”.

### Aderência técnica

Confirme RN e senioridade nas responsabilidades/requisitos. Registre separadamente lacunas nos requisitos, perguntas obrigatórias do formulário que afetem a aderência e diferenciais. Sem CV ou evidência do candidato, classifique aderência ao perfil solicitado, não probabilidade de aprovação.

## Remuneração

- Preserve moeda, intervalo (hora/mês/ano), localidade aplicável, regime e composição (base, bônus, equity). Ausência de valor = “não divulgada”.
- Uma faixa dos EUA não vira faixa Brasil. Faixa publicada pela empresa pode não se aplicar à localidade; sinalize isso antes de comparar.
- Estimativa de agregador fica separada, com fonte/data e rótulo de estimativa. Não preencha lacunas com benchmarks fixos nem atribua política salarial global a uma empresa sem fonte atual.
- Converta valores somente quando útil, mostrando fórmula, premissas e câmbio datado. Não suponha horas faturáveis, benefícios ou equivalência entre CLT, PJ e contractor. Não confunda valor cobrado ao cliente com pagamento ao profissional.

## Ranking e entrega

Inclua na lista principal somente vagas ativas verificadas, com elegibilidade Brasil confirmada pelo anúncio e aderência ao escopo. Ordene por critérios explícitos do usuário; na ausência deles, priorize aderência RN/senioridade, clareza de contratação no Brasil e remuneração aplicável. Justifique cada prioridade em uma frase; não infira solidez ou velocidade de resposta pelo nome da empresa.

Abra com data/hora e fuso da verificação, tipo de execução (busca ampla ou teste parcial), escopo e limitações relevantes. Use uma tabela compacta:

| Prioridade | Empresa / vaga | Evidência Brasil | Remuneração | Aderência / ressalva | Fonte oficial / candidatura |
|---|---|---|---|---|---|

A data comum pode valer para todas as linhas; indique exceções. Separe pendentes, vagas adjacentes e talent pools quando houver. Na seção adjacente, inclua vagas mobile relevantes que passaram por status e elegibilidade Brasil, mesmo sem RN, com stack, senioridade e diferença para o alvo; não as conte entre as prioridades RN. Liste descartes relevantes com motivo e fonte, evitando ruído. Sugira até três candidaturas prioritárias sustentadas pelos dados; não complete a quantidade com vagas inadequadas. Se nenhuma passar, diga isso e explique os bloqueios.

Em atualizações, compare com a lista anterior disponível: nova na busca, alterada, ainda ativa, encerrada ou não verificável. “Nova na busca” não significa recém-publicada. Sem lista anterior, não afirme mudanças.

Feche com cobertura por canal: o que foi consultado, bloqueado e não consultado, quantos boards foram checados e quantos novos foram descobertos. Não chame a busca de “lista completa” nem conclua que não há outras vagas no mercado; descreva a cobertura realizada. Pare após cobrir os canais combinados e validar as candidatas encontradas; amplie a pesquisa se faltarem resultados pertinentes, sem repetir buscas equivalentes indefinidamente.

## Monitoramento recorrente

Se o usuário pedir acompanhamento ou alertas, use [referências de monitoramento](references/monitoring.md) para guardar estado e comparar execuções. A skill define critérios de pesquisa e validação; a execução periódica depende de um agendador e de um canal de entrega configurados à parte. Não trate acesso a um MCP como agendamento automático.

Avise sobre vagas recém-qualificadas somente após verificar anúncio oficial ativo, elegibilidade Brasil e aderência RN/senioridade. Na primeira execução, estabeleça uma base de comparação; não chame vagas já existentes de recém-publicadas. Sem estado anterior confiável, informe apenas as vagas encontradas agora. Não envie candidaturas sem pedido explícito.

## Consolidação entre fontes

Em monitoramento, siga [o procedimento diário](references/monitoring.md). Pesquise em PT e EN, Brasil, LATAM e global separadamente. Inclua Frontend, Product, Platform e Full Stack quando o trabalho envolver RN diretamente. Exclua bancos de talentos e menções apenas opcionais do total principal. Não limite a coleta aos cinco melhores resultados.
