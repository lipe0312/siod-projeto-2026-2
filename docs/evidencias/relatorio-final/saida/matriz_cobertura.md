# Matriz de cobertura dos critérios do AB+S

Gerada de `pipeline/cobertura.py`; não editar à mão.

| AB+S | Critério | Situação | Fonte | Camada ou URL | Versão e data | Geometria | Condição ou motivo | Data da carga |
|---|---|---|---|---|---|---|---|---|
| 1 | Fundiária: dados cadastrais | não verificado | INCRA (SNCR) | não se aplica | não se aplica | não se aplica | Motivo: consulta pública do SNCR com hCaptcha, sem a situação cadastral; o CCIR trazido pelo produtor supre | não se aplica |
| 2 | Fundiária: dados geoespaciais | não verificado | SIGEF-GEO (INCRA) | não se aplica | não se aplica | não se aplica | Motivo: SIGEF exige login gov.br e o acervo do INCRA está fora do ar; sem acesso aberto | não se aplica |
| 3 | Ambiental: CAR | parcial | SICAR (SFB) | WFS sicar:sicar_imoveis_{uf} (ADR 0007) | consulta sob demanda; data da consulta na ficha | polígono do CAR consultado por UF | Status CA/SU: pendência; PE/notifica: indício; CAR principal se fração do objeto no CAR ≥ 0,50; tangente se < 0,05 e largura < 30 m. Vínculo CAR-SNCR não verificado | não disponível localmente |
| 4 | Trabalhista: Lista Suja | verificado | MTE (Lista Suja) | PDF oficial do MTE | data "Cadastro atualizado em" do PDF | nenhuma (só documento, por HMAC) | Documento pseudonimizado consta na lista: pendência | 03/11/2026 |
| 5 | Sobreposição: terras indígenas | verificado | FUNAI | WFS Funai:tis_poligonais | data da carga no lago (meta.carga) | polígonos das terras indígenas | Sobreposição com o CAR: pendência (fração do CAR; ADR 0014) | 03/11/2026 |
| 6 | Sobreposição: área quilombola | verificado | INCRA (via CMR/FUNAI) e IBGE 2022 | WFS CMR-PUBLICO:lim_quilombolas_a; IBGE Censo 2022 | carga no lago; IBGE em 2022-07-31 | polígonos de territórios quilombolas | Sobreposição com o CAR: pendência; em estudo, título anulado ou fase em branco: indício (ADR 0016) | 03/11/2026 |
| 7 | Ambiental: embargos do IBAMA | verificado | IBAMA | termo de embargo (Portal de Dados Abertos) | data da carga no lago (meta.carga) | polígono, coordenada ou documento do embargo | Embargo por documento ou sobreposição: pendência; CAR principal se fração do objeto no CAR ≥ 0,50; tangente se < 0,05 e largura < 30 m | 03/11/2026 |
| 8 | Sobreposição: CAR x SIGEF-GEO | não verificado | CAR e SIGEF-GEO | não se aplica | não se aplica | não se aplica | Motivo: depende do critério 2, que não é verificável | não se aplica |
| 9 | Sobreposição: unidade de conservação | verificado | MMA (CNUC) | CKAN unidadesdeconservacao (dados.mma.gov.br) | recurso do CKAN e data da carga no lago | polígonos das UCs (ponto onde esquemático) | Proteção integral: pendência; APA, ARIE e RPPN (uso sustentável) e ponto: indício | 03/11/2026 |
| EUDR | Desmatamento após o corte (EUDR) | verificado | INPE (DETER e PRODES) | WFS/arquivo TerraBrasilis (https://terrabrasilis.dpi.inpe.br) | data da carga no lago; ano do PRODES | polígonos de alerta DETER e incrementos PRODES | Alerta após 31/12/2020; PRODES confirma se cobertura ≥ 10% | 03/11/2026 |
