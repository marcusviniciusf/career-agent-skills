# Monitoramento de vagas

Use estas regras apenas quando o usuário pedir acompanhamento contínuo, alertas ou comparação entre execuções.

## Fontes e validação

- Mantenha um catálogo próprio de URLs de boards confirmadas nas carreiras das empresas. Consulte os anúncios públicos de Ashby, Greenhouse e Lever com a navegação do agente; use buscas web para descobrir empresas e boards adicionais. Um catálogo de terceiros ou MCP é opcional e nunca é necessário para a execução. Verifique as condições específicas de cada vaga usando os três critérios do `SKILL.md`.
- Não fixe uma lista de empresas, um número prometido de empresas cobertas ou a disponibilidade de um MCP. Registre fontes consultadas, falhas e cobertura por execução. Respeite paginação, limites e termos de acesso; não contorne login ou CAPTCHA.
- Além de atualizar boards já cadastrados, faça rodadas periódicas de descoberta de novas empresas pelos canais do `SKILL.md`. Registre quando cada canal foi tentado pela última vez; alertas baseados apenas no catálogo atual devem declarar essa limitação quando houver relatório de cobertura.
- Distinga `published_at` (publicação, se confiável), `source_found_at` (descoberta pela fonte) e `checked_at` (verificação própria). Um item novo no catálogo pode ser uma vaga antiga.

## Estado mínimo

Compare apenas buscas com o mesmo objetivo e mercado. Separe históricos por perfil. Use a lista anterior da conversa ou um registro fornecido pelo usuário. Se não houver persistência, devolva uma tabela reutilizável para a próxima busca. Só grave arquivos em local privado quando solicitado. Não grave CV, credenciais ou dados pessoais. Cada registro precisa de:

- chave estável: ATS + empresa/board + ID da requisição; na falta de ID, URL oficial canônica;
- URL oficial, título, empresa e primeira/última verificação;
- status do anúncio, compatibilidade geográfica, aderência à função e links/trechos que sustentam cada decisão;
- data de publicação apenas se a fonte a informar, assinatura dos campos relevantes e momento do último alerta.

Na primeira execução, salve uma base e apresente os resultados como “encontrados na primeira varredura”, sem alerta de novidade. Em execuções seguintes, compare pela chave estável: registre `nova na busca`, `alterada`, `ainda ativa`, `encerrada` ou `não verificável`. Uma candidata antes pendente que passou a cumprir os três critérios pode receber o primeiro alerta, mesmo que seu ID já estivesse no estado. Mudança de título ou espelho da mesma requisição não gera alerta duplicado. Se a vaga sumiu de uma fonte parcial, com erro ou ainda não consultada, preserve o estado anterior. Use os critérios de encerramento do `SKILL.md` para resolver a situação.

## Alertas

Inclua apenas vagas que passaram pelos três critérios, que ainda não foram alertadas e cuja descoberta/qualificação ocorreu desde a última execução confiável. Cada alerta deve trazer empresa, cargo, evidência de localização e modalidade, por que se encaixa, remuneração aplicável ou “não divulgada”, link oficial e datas distintas de publicação/descoberta/verificação quando disponíveis. Use “nova para este monitor” ou “recém-qualificada”; só diga “publicada hoje” quando a fonte oficial sustentar a data.

Se não houver vaga nova qualificada, não envie aviso repetitivo, salvo se o usuário pedir relatório de status. Se houver falhas de cobertura, preserve o estado anterior e relate a lacuna no próximo relatório apropriado; não produza “zero vagas” como se a varredura tivesse sido completa. O canal, frequência e horário são escolhas da automação, não da skill. Candidaturas e mensagens externas exigem autorização própria.

## Procedimento diário

Revalide primeiro as vagas anteriores e depois pesquise novas pelo [roteiro por canal](discovery.md). Ao encontrar o mesmo anúncio em mais de um lugar, registre as origens juntas. Conflitos de status, localização ou requisitos ficam pendentes até resolução. Uma fonte bloqueada preserva a última observação, sem renovar a data de verificação.

Se não houver agendador, informe essa limitação e entregue a comparação atual. Não prometa notificações futuras sem confirmar a configuração.
