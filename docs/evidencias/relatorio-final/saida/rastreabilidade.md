# Rastreabilidade: da ficha à origem

Gerado por `docs/evidencias/relatorio-final/04_rastreabilidade.py` a partir do lago local; não editar à mão. Colunas de documento e geometria ficam de fora da saída.

Última demonstração: execução `4f11f7b3-b730-466d-9d55-addb4100c47b` de 09/12/2026 01:04, código `4a5e3d7`, 17 imóvel(is), 62 evidência(s).

## Embargo IBAMA

**1. Rótulo na ficha** (`MG-3148103-627F1606409049ABAB34A913E6F37010.html`, CAR `MG-3148103-627F1606409049ABAB34A913E6F37010`): Embargo IBAMA · ✕ pendência

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 23c9d064-8e9c-4453-8844-f1dff5f5215e |
| `chave` | embargo |
| `criterio_ab_s` | 7 |
| `situacao` | pendência |
| `evidencia` | 1 embargo(s): TAD 0VJPH08D (polígono) |
| `fonte` | IBAMA |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 8fb83553-0cfa-4bc3-9c6e-a333871cb4bd |
| `chave_criterio` | embargo |
| `tabela` | ref.embargo_ibama |
| `registro_id` | 0VJPH08D--1833706 |
| `carga_id` | ibama_embargos:20261103T210432 |
| `classe` | principal |
| `inter_ha` | 33.4355 |
| `fracao_objeto` | 1.0000 |
| `fracao_car` | — |
| `data_imagem` | — |

`detalhes_json`:

| campo | valor |
|---|---|
| `num_tad` | 0VJPH08D |
| `ser_tad` | — |
| `data_embargo` | 2023-10-25T15:44:00.000 |
| `area_ha` | 33.3322 |
| `descricao_infracao` | Ficam embargadas quaisquer atividades na área de 33.3 hectares objeto do auto de infração supracitado, descrita em mapa no respectivo processo administrativo, até decisão ulterior,  condicionada à apresentação de documentação que comprove a regularização da atividade.'' |
| `municipio` | Patrocínio |
| `uf` | MG |
| `situacao` | ativo |
| `data_desembargo` | — |
| `como` | polígono |
| `geometria_base` | car |

**4. Registro de origem em `ref.embargo_ibama`** (id_embargo = `0VJPH08D--1833706`)

| campo | valor |
|---|---|
| `id_embargo` | 0VJPH08D--1833706 |
| `num_tad` | 0VJPH08D |
| `ser_tad` | — |
| `seq_tad` | 1833706 |
| `data_embargo` | 25/10/2023 15:44 |
| `data_ultima_alteracao` | 20/01/2025 14:24 |
| `pos_corte_eudr` | True |
| `cod_municipio` | 3148103 |
| `municipio` | Patrocínio |
| `uf` | MG |
| `latitude` | -18.7733 |
| `longitude` | -46.8922 |
| `area_ha` | 33.3322 |
| `biomas` | — |
| `descricao_infracao` | Ficam embargadas quaisquer atividades na área de 33.3 hectares objeto do auto de infração supracitado, descrita em mapa no respectivo processo administrativo, até decisão ulterior,  condicionada à apresentação de documentação que comprove a regularização da atividade.'' |
| `situacao` | ativo |
| `data_desembargo` | — |
| `carga_id` | ibama_embargos:20261103T210432 |

**5. Carga em `meta.carga`**

| campo | valor |
|---|---|
| `carga_id` | ibama_embargos:20261103T210432 |
| `fonte` | ibama_embargos |
| `tipo_dado` | tabular (CSV), Portal de Dados Abertos do IBAMA |
| `iniciada_em` | 03/11/2026 21:04 |
| `status` | ok |
| `url` | https://stibamadadosabertosprd.blob.core.windows.net/dados-abertos/dados/TERMOS_DE_EMBARGO/TERMO_EMBARGO/termo_de_embargo.csv |
| `sha256_entrada` | fe68443566461a7869f284e062e00a99eec747025a889e3cc87166bcbdca1309 |
| `registros_produzidos` | 110377 |

**6. `diag.execucao`**

| campo | valor |
|---|---|
| `execucao_id` | 4f11f7b3-b730-466d-9d55-addb4100c47b |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:04 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 4a5e3d7 |

## Alerta DETER confirmado pelo PRODES

**1. Rótulo na ficha** (`MS-5003207-620BD0D082F34232BBBFCF2F71811690.html`, CAR `MS-5003207-620BD0D082F34232BBBFCF2F71811690`): Desmatamento após 31/12/2020 (EUDR) · ✕ pendência

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 17939c57-54c4-4509-9b7f-3171cfb84732 |
| `chave` | desmatamento |
| `criterio_ab_s` | — |
| `situacao` | pendência |
| `evidencia` | 12 alerta(s) DETER (360.1 ha no imóvel): 7 não confirmado, 4 confirmado, 1 aguardando consolidação; 4 polígono(s) PRODES após 2020 (341.1 ha no imóvel) |
| `fonte` | INPE DETER e PRODES |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 5f10ac33-68bc-4108-a5d8-e51625a6ce37 |
| `chave_criterio` | desmatamento |
| `tabela` | ref.alerta_deter |
| `registro_id` | pantanal:41818b34-18fa-44c1-82e7-9f08698bee58:fbca41f69025 |
| `carga_id` | inpe_deter:20261103T210437 |
| `classe` | principal |
| `inter_ha` | 88.2487 |
| `fracao_objeto` | 0.9811 |
| `fracao_car` | — |
| `data_imagem` | 18/12/2023 |

`detalhes_json`:

| campo | valor |
|---|---|
| `camada` | pantanal |
| `classe_deter` | DESMATAMENTO_CR |
| `area_km2` | 0.8967 |
| `satelite` |  |
| `situacao_prodes` | confirmado |
| `anos_prodes` | 2024 |
| `fracao_prodes_posterior` | 0.9446 |
| `fracao_prodes_anterior` | 0.0000 |
| `uuids_prodes_posterior` | 9ff95ceb-1e25-46c0-8840-3ab0c4691dc2 |
| `geometria_base` | car |

**4. Registro de origem em `ref.alerta_deter`** (id_alerta = `pantanal:41818b34-18fa-44c1-82e7-9f08698bee58:fbca41f69025`)

| campo | valor |
|---|---|
| `id_alerta` | pantanal:41818b34-18fa-44c1-82e7-9f08698bee58:fbca41f69025 |
| `camada` | pantanal |
| `gid` | 41818b34-18fa-44c1-82e7-9f08698bee58 |
| `classe` | DESMATAMENTO_CR |
| `data_imagem` | 18/12/2023 |
| `mes_publicacao` | — |
| `uf` | MS |
| `cod_municipio` | — |
| `municipio` | — |
| `area_km2` | 0.8967 |
| `satelite` |  |
| `sensor` |  |
| `carga_id` | inpe_deter:20261103T210437 |

Incremento PRODES que confirmou o alerta (`ref.desmatamento_prodes`, uuid = `9ff95ceb-1e25-46c0-8840-3ab0c4691dc2`):

| campo | valor |
|---|---|
| `uuid` | 9ff95ceb-1e25-46c0-8840-3ab0c4691dc2 |
| `bioma` | pantanal |
| `ano_prodes` | 2024 |
| `data_imagem` | 27/08/2024 |
| `uf` | MS |
| `uf_fonte` | MS |
| `data_publicacao` | — |
| `classe` | d2024 |
| `area_km2_fonte` | 1.7252 |
| `area_km2` | 1.7227 |
| `satelite` | Sentinel-2 |
| `sensor` | MSI |
| `carga_id` | inpe_prodes:20261103T210506 |

**5. Carga em `meta.carga`**

| campo | valor |
|---|---|
| `carga_id` | inpe_deter:20261103T210437 |
| `fonte` | inpe_deter |
| `tipo_dado` | API (WFS/GeoJSON) |
| `iniciada_em` | 03/11/2026 21:04 |
| `status` | ok |
| `url` | https://terrabrasilis.dpi.inpe.br/geoserver/{camada}/ows |
| `sha256_entrada` | — |
| `registros_produzidos` | 247970 |

**6. `diag.execucao`**

| campo | valor |
|---|---|
| `execucao_id` | 4f11f7b3-b730-466d-9d55-addb4100c47b |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:04 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 4a5e3d7 |
