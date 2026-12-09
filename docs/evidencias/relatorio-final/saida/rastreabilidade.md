# Rastreabilidade: da ficha à origem

Gerado por `docs/evidencias/relatorio-final/04_rastreabilidade.py` a partir do lago local; não editar à mão. Colunas de documento e geometria ficam de fora da saída.

Última demonstração: execução `c31a37f2-1c0f-4009-9ee2-2415737f45f3` de 09/12/2026 01:08, código `be6d178`, 17 imóvel(is), 62 evidência(s).

## Embargo IBAMA

**1. Rótulo na ficha** (`MG-3148103-627F1606409049ABAB34A913E6F37010.html`, CAR `MG-3148103-627F1606409049ABAB34A913E6F37010`): Embargo IBAMA · ✕ pendência

**0. Chaves que a ficha mostra** (seção Rastreabilidade)

| campo | valor |
|---|---|
| `execucao_id na ficha` | — |
| `resultado_id na ficha` | — |
| `execucao_id no lago` | c31a37f2-1c0f-4009-9ee2-2415737f45f3 |
| `resultado_id no lago` | 2da19ef4-2e34-4f44-8ddd-17a59c20e92a |

Ficha gravada antes da issue #60: não traz as chaves; o elo ficha → lago fica sem conferência.

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 2da19ef4-2e34-4f44-8ddd-17a59c20e92a |
| `chave` | embargo |
| `criterio_ab_s` | 7 |
| `situacao` | pendência |
| `evidencia` | 1 embargo(s): TAD 0VJPH08D (polígono) |
| `fonte` | IBAMA |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 3fc5e69a-3617-46f6-9132-1e1c4e2882b7 |
| `chave_criterio` | embargo |
| `tabela` | ref.embargo_ibama |
| `registro_id` | 0VJPH08D--1833706 |
| `carga_id` | ibama_embargos:20261103T210432 |
| `classe` | principal |
| `inter_ha` | 33.4355 |
| `fracao_objeto` | 1.0000 |
| `fracao_car` | — |
| `largura_m` | 218.3849 |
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
| `execucao_id` | c31a37f2-1c0f-4009-9ee2-2415737f45f3 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:08 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | be6d178 |

## Alerta DETER confirmado pelo PRODES

**1. Rótulo na ficha** (`MG-3148103-6245AC9B371A4422B2FA8011CFCC5566.html`, CAR `MG-3148103-6245AC9B371A4422B2FA8011CFCC5566`): Desmatamento após 31/12/2020 (EUDR) · ✕ pendência

**0. Chaves que a ficha mostra** (seção Rastreabilidade)

| campo | valor |
|---|---|
| `execucao_id na ficha` | — |
| `resultado_id na ficha` | — |
| `execucao_id no lago` | c31a37f2-1c0f-4009-9ee2-2415737f45f3 |
| `resultado_id no lago` | 1ab63e2d-221c-4cb2-a352-5be766f66969 |

Ficha gravada antes da issue #60: não traz as chaves; o elo ficha → lago fica sem conferência.

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 1ab63e2d-221c-4cb2-a352-5be766f66969 |
| `chave` | desmatamento |
| `criterio_ab_s` | — |
| `situacao` | pendência |
| `evidencia` | 3 alerta(s) DETER (56.6 ha no imóvel): 2 confirmado, 1 não confirmado; 8 polígono(s) PRODES após 2020 (64.7 ha no imóvel) |
| `fonte` | INPE DETER e PRODES |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 95f3ce03-4803-4de7-8b13-340bbf5122c4 |
| `chave_criterio` | desmatamento |
| `tabela` | ref.alerta_deter |
| `registro_id` | cerrado:2011289_hist:44c5d9587dc5 |
| `carga_id` | inpe_deter:20261103T210437 |
| `classe` | principal |
| `inter_ha` | 8.4585 |
| `fracao_objeto` | 1.0000 |
| `fracao_car` | — |
| `largura_m` | 128.7852 |
| `data_imagem` | 04/08/2022 |

`detalhes_json`:

| campo | valor |
|---|---|
| `camada` | cerrado |
| `classe_deter` | DESMATAMENTO_CR |
| `area_km2` | 0.0854 |
| `satelite` | CBERS-4 |
| `situacao_prodes` | confirmado |
| `anos_prodes` | 2023 |
| `fracao_prodes_posterior` | 0.9154 |
| `fracao_prodes_anterior` | 0.0000 |
| `uuids_prodes_posterior` | e714809b-4a32-43e0-b8ba-158c27645bf1 |
| `geometria_base` | car |

**4. Registro de origem em `ref.alerta_deter`** (id_alerta = `cerrado:2011289_hist:44c5d9587dc5`)

| campo | valor |
|---|---|
| `id_alerta` | cerrado:2011289_hist:44c5d9587dc5 |
| `camada` | cerrado |
| `gid` | 2011289_hist |
| `classe` | DESMATAMENTO_CR |
| `data_imagem` | 04/08/2022 |
| `mes_publicacao` | 01/08/2022 |
| `uf` | MG |
| `cod_municipio` | 3148103 |
| `municipio` | Patrocínio |
| `area_km2` | 0.0854 |
| `satelite` | CBERS-4 |
| `sensor` | AWFI |
| `carga_id` | inpe_deter:20261103T210437 |

O registro vigente é da mesma carga usada pela evidência.

Incremento PRODES que confirmou o alerta (`ref.desmatamento_prodes`, uuid = `e714809b-4a32-43e0-b8ba-158c27645bf1`):

| campo | valor |
|---|---|
| `uuid` | e714809b-4a32-43e0-b8ba-158c27645bf1 |
| `bioma` | cerrado |
| `ano_prodes` | 2023 |
| `data_imagem` | 10/07/2023 |
| `uf` | MG |
| `uf_fonte` | MG |
| `data_publicacao` | 16/10/2026 |
| `classe` | d2023 |
| `area_km2_fonte` | 0.3151 |
| `area_km2` | 0.3147 |
| `satelite` | Landsat8 |
| `sensor` | OLI |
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
| `execucao_id` | c31a37f2-1c0f-4009-9ee2-2415737f45f3 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:08 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | be6d178 |
