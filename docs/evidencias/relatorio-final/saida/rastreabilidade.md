# Rastreabilidade: da ficha à origem

Gerado por `docs/evidencias/relatorio-final/04_rastreabilidade.py` a partir do lago local; não editar à mão. Colunas de documento e geometria ficam de fora da saída.

Última demonstração: execução `a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4` de 09/12/2026 10:58, código `35c3dd3`, 17 imóvel(is), 62 evidência(s).

## Embargo IBAMA

**1. Rótulo na ficha** (`MG-3148103-A63D0A01090844CF89342D2544C5847F.html`, CAR `MG-3148103-A63D0A01090844CF89342D2544C5847F`): Embargo IBAMA · ✕ pendência

**0. Chaves que a ficha mostra** (seção Rastreabilidade)

| campo | valor |
|---|---|
| `execucao_id na ficha` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `resultado_id na ficha` | 17627be5-5a28-49e6-8bc5-2c594c044bec |
| `execucao_id no lago` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `resultado_id no lago` | 17627be5-5a28-49e6-8bc5-2c594c044bec |

As chaves da ficha são as mesmas de `diag.resultado_imovel`.

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 17627be5-5a28-49e6-8bc5-2c594c044bec |
| `chave` | embargo |
| `criterio_ab_s` | 7 |
| `situacao` | pendência |
| `evidencia` | 2 embargo(s): TAD 2X4MM2H9 (polígono), TAD GIPXHOIX (polígono) |
| `fonte` | IBAMA |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 86082964-df0d-42eb-9edd-f0c5a678a6e8 |
| `chave_criterio` | embargo |
| `tabela` | ref.embargo_ibama |
| `registro_id` | 2X4MM2H9--1834744 |
| `carga_id` | ibama_embargos:20261103T210432 |
| `classe` | parcial |
| `inter_ha` | 8.1689 |
| `fracao_objeto` | 0.1853 |
| `fracao_car` | — |
| `largura_m` | 70.7732 |
| `data_imagem` | — |

`detalhes_json`:

| campo | valor |
|---|---|
| `num_tad` | 2X4MM2H9 |
| `ser_tad` | — |
| `data_embargo` | 2023-11-23T10:14:50.000 |
| `area_ha` | 43.9412 |
| `descricao_infracao` | Ficam embargadas quaisquer atividades na área de 43,94 hectares objeto do auto de infração supracitado, descrita em mapa no respectivo processo administrativo, até decisão ulterior, condicionada à apresentação de documentação que comprove a regularização da atividade. |
| `municipio` | Patrocínio |
| `uf` | MG |
| `situacao` | ativo |
| `data_desembargo` | — |
| `como` | polígono |
| `geometria_base` | car |

**4. Registro de origem em `ref.embargo_ibama`** (id_embargo = `2X4MM2H9--1834744`)

| campo | valor |
|---|---|
| `id_embargo` | 2X4MM2H9--1834744 |
| `num_tad` | 2X4MM2H9 |
| `ser_tad` | — |
| `seq_tad` | 1834744 |
| `data_embargo` | 23/11/2023 10:14 |
| `data_ultima_alteracao` | 17/01/2024 16:00 |
| `pos_corte_eudr` | True |
| `cod_municipio` | 3148103 |
| `municipio` | Patrocínio |
| `uf` | MG |
| `latitude` | -18.7819 |
| `longitude` | -46.8865 |
| `area_ha` | 43.9412 |
| `biomas` | — |
| `descricao_infracao` | Ficam embargadas quaisquer atividades na área de 43,94 hectares objeto do auto de infração supracitado, descrita em mapa no respectivo processo administrativo, até decisão ulterior, condicionada à apresentação de documentação que comprove a regularização da atividade. |
| `situacao` | ativo |
| `data_desembargo` | — |
| `carga_id` | ibama_embargos:20261103T210432 |

O registro vigente é da mesma carga usada pela evidência.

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
| `execucao_id` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 10:58 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 35c3dd3 |

## Alerta DETER confirmado pelo PRODES

**1. Rótulo na ficha** (`MG-3148103-A63D0A01090844CF89342D2544C5847F.html`, CAR `MG-3148103-A63D0A01090844CF89342D2544C5847F`): Desmatamento após 31/12/2020 (EUDR) · ✕ pendência

**0. Chaves que a ficha mostra** (seção Rastreabilidade)

| campo | valor |
|---|---|
| `execucao_id na ficha` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `resultado_id na ficha` | 17627be5-5a28-49e6-8bc5-2c594c044bec |
| `execucao_id no lago` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `resultado_id no lago` | 17627be5-5a28-49e6-8bc5-2c594c044bec |

As chaves da ficha são as mesmas de `diag.resultado_imovel`.

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 17627be5-5a28-49e6-8bc5-2c594c044bec |
| `chave` | desmatamento |
| `criterio_ab_s` | — |
| `situacao` | pendência |
| `evidencia` | 2 alerta(s) DETER (24.9 ha no imóvel): 1 já suprimido antes, 1 confirmado; 3 polígono(s) PRODES após 2020 (23.9 ha no imóvel) |
| `fonte` | INPE DETER e PRODES |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 10c5612f-96e2-4e6a-b36b-ed91647c8228 |
| `chave_criterio` | desmatamento |
| `tabela` | ref.alerta_deter |
| `registro_id` | cerrado:2042384_hist:31d623cd6f75 |
| `carga_id` | inpe_deter:20261103T210437 |
| `classe` | parcial |
| `inter_ha` | 1.6811 |
| `fracao_objeto` | 0.0564 |
| `fracao_car` | — |
| `largura_m` | 42.2520 |
| `data_imagem` | 25/02/2024 |

`detalhes_json`:

| campo | valor |
|---|---|
| `camada` | cerrado |
| `classe_deter` | DESMATAMENTO_CR |
| `area_km2` | 0.2997 |
| `satelite` | AMAZONIA-1 |
| `situacao_prodes` | confirmado |
| `anos_prodes` | 2024 |
| `fracao_prodes_posterior` | 0.1034 |
| `fracao_prodes_anterior` | 0.0000 |
| `uuids_prodes_posterior` | a36fb917-8f4f-4d85-a24a-02e069311316;bc962dc2-06f0-49b6-a3e0-74e2b48d06cb |
| `uuids_prodes_anterior` |  |
| `geometria_base` | car |

**4. Registro de origem em `ref.alerta_deter`** (id_alerta = `cerrado:2042384_hist:31d623cd6f75`)

| campo | valor |
|---|---|
| `id_alerta` | cerrado:2042384_hist:31d623cd6f75 |
| `camada` | cerrado |
| `gid` | 2042384_hist |
| `classe` | DESMATAMENTO_CR |
| `data_imagem` | 25/02/2024 |
| `mes_publicacao` | 01/02/2024 |
| `uf` | MG |
| `cod_municipio` | 3148103 |
| `municipio` | Patrocínio |
| `area_km2` | 0.2997 |
| `satelite` | AMAZONIA-1 |
| `sensor` | WFI |
| `carga_id` | inpe_deter:20261103T210437 |

O registro vigente é da mesma carga usada pela evidência.

Incremento PRODES que confirmou o alerta (`ref.desmatamento_prodes`, uuid = `a36fb917-8f4f-4d85-a24a-02e069311316`):

| campo | valor |
|---|---|
| `uuid` | a36fb917-8f4f-4d85-a24a-02e069311316 |
| `bioma` | cerrado |
| `ano_prodes` | 2024 |
| `data_imagem` | 11/08/2024 |
| `uf` | MG |
| `uf_fonte` | MG |
| `data_publicacao` | 16/10/2026 |
| `classe` | d2024 |
| `area_km2_fonte` | 0.0317 |
| `area_km2` | 0.0316 |
| `satelite` | Sentinel-2 |
| `sensor` | MSI |
| `carga_id` | inpe_prodes:20261103T210506 |

Carga do incremento em `meta.carga`:

| campo | valor |
|---|---|
| `carga_id` | inpe_prodes:20261103T210506 |
| `fonte` | inpe_prodes |
| `tipo_dado` | arquivo (shapefile por bioma), lote das 27 UFs com verificação mensal |
| `iniciada_em` | 03/11/2026 21:05 |
| `status` | ok |
| `url` | — |
| `sha256_entrada` | — |
| `registros_produzidos` | 1494010 |

Incremento PRODES que confirmou o alerta (`ref.desmatamento_prodes`, uuid = `bc962dc2-06f0-49b6-a3e0-74e2b48d06cb`):

| campo | valor |
|---|---|
| `uuid` | bc962dc2-06f0-49b6-a3e0-74e2b48d06cb |
| `bioma` | cerrado |
| `ano_prodes` | 2024 |
| `data_imagem` | 11/08/2024 |
| `uf` | MG |
| `uf_fonte` | MG |
| `data_publicacao` | 16/10/2026 |
| `classe` | d2024 |
| `area_km2_fonte` | 0.0297 |
| `area_km2` | 0.0296 |
| `satelite` | Sentinel-2 |
| `sensor` | MSI |
| `carga_id` | inpe_prodes:20261103T210506 |

Carga do incremento em `meta.carga`:

| campo | valor |
|---|---|
| `carga_id` | inpe_prodes:20261103T210506 |
| `fonte` | inpe_prodes |
| `tipo_dado` | arquivo (shapefile por bioma), lote das 27 UFs com verificação mensal |
| `iniciada_em` | 03/11/2026 21:05 |
| `status` | ok |
| `url` | — |
| `sha256_entrada` | — |
| `registros_produzidos` | 1494010 |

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
| `execucao_id` | a0f3c15c-4ab8-41e3-834e-c50c5cdc49e4 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 10:58 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 35c3dd3 |
