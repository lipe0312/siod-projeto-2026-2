# Matriz de cobertura dos critérios do AB+S

Gerada de `pipeline/cobertura.py`; não editar à mão.

| AB+S | Critério | Situação | Fonte | Camada ou URL | Versão e data | Geometria | Condição ou motivo | Data da carga |
|---|---|---|---|---|---|---|---|---|
| 1 | Fundiária: dados cadastrais | não verificado | INCRA (SNCR) | não se aplica | não se aplica | não se aplica | Motivo: A consulta pública do SNCR tem hCaptcha e não traz a situação cadastral; o CCIR trazido pelo produtor no atendimento supre o dado | não se aplica |
| 2 | Fundiária: dados geoespaciais | não verificado | SIGEF-GEO (INCRA) | não se aplica | não se aplica | não se aplica | Motivo: Acervo do INCRA sem DNS também de uma máquina no Brasil (02/11/2026) e SIGEF com login gov.br; o espelho do CMR/FUNAI só tem parcelas em volta de terras indígenas (ADR 0016) | não se aplica |
| 3 | Ambiental: CAR | parcial | SICAR (SFB) | WFS sicar:sicar_imoveis_{uf} (ADR 0007) | consulta sob demanda; data da consulta na ficha | polígono do CAR consultado por UF | Status CA/SU: pendência; PE/notifica: indício; CAR principal se fração do objeto no CAR ≥ 0,50; tangente se < 0,05 e largura < 30 m. Vínculo CAR-SNCR não verificado | consulta sob demanda (SICAR) |
| 4 | Trabalhista: Lista Suja | verificado | MTE (Lista Suja) | PDF oficial do MTE | data "Cadastro atualizado em" do PDF | nenhuma (só documento, por HMAC) | Documento pseudonimizado consta na lista: pendência | 03/11/2026 |
| 5 | Sobreposição: terras indígenas | verificado | FUNAI | WFS Funai:tis_poligonais | data da carga no lago (meta.carga) | polígonos das terras indígenas | Sobreposição com o CAR: pendência (fração do CAR; ADR 0014) | 03/11/2026 |
| 6 | Sobreposição: área quilombola | verificado | INCRA (via CMR/FUNAI) e IBGE 2022 | WFS CMR-PUBLICO:lim_quilombolas_a; IBGE Censo 2022 | carga no lago; IBGE em 2022-07-31 | polígonos de territórios quilombolas | Sobreposição com o CAR: pendência; em estudo, título anulado ou fase em branco: indício (ADR 0016) | 03/11/2026 |
| 7 | Ambiental: embargos do IBAMA | verificado | IBAMA | termo de embargo (Portal de Dados Abertos) | data da carga no lago (meta.carga) | polígono, coordenada ou documento do embargo | Embargo por documento ou sobreposição: pendência; CAR principal se fração do objeto no CAR ≥ 0,50; tangente se < 0,05 e largura < 30 m | 03/11/2026 |
| 8 | Sobreposição: CAR x SIGEF-GEO | não verificado | CAR e SIGEF-GEO | não se aplica | não se aplica | não se aplica | Motivo: Depende do critério 2 | não se aplica |
| 9 | Sobreposição: unidade de conservação | verificado | MMA (CNUC) | CKAN unidadesdeconservacao (dados.mma.gov.br) | recurso do CKAN e data da carga no lago | polígonos das UCs (ponto onde esquemático) | Proteção integral: pendência; APA, ARIE e RPPN (uso sustentável) e ponto: indício | 03/11/2026 |
| EUDR | Desmatamento após o corte (EUDR) | verificado | INPE (DETER e PRODES) | WFS/arquivo TerraBrasilis (https://terrabrasilis.dpi.inpe.br) | data da carga no lago; ano do PRODES | polígonos de alerta DETER e incrementos PRODES | Alerta após 31/12/2020; PRODES confirma se cobertura ≥ 10% | DETER 03/11/2026; PRODES 03/11/2026 |
