# Rastreabilidade: da ficha à origem

Gerado por `docs/evidencias/relatorio-final/04_rastreabilidade.py` a partir do lago local; não editar à mão. Colunas de documento e geometria ficam de fora da saída.

Última demonstração: execução `4c51ecf5-f84a-4fff-b0df-49788249b500` de 09/12/2026 01:01, código `1977d67`, 17 imóvel(is), 62 evidência(s).

## Embargo IBAMA

**1. Rótulo na ficha** (`MG-3166808-A726F93D7AFF4A0883BFDEA10D64B1F4.html`, CAR `MG-3166808-A726F93D7AFF4A0883BFDEA10D64B1F4`): Embargo IBAMA · ✕ pendência

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 0b57d5ac-375a-44ab-947a-0aec7fd84009 |
| `chave` | embargo |
| `criterio_ab_s` | 7 |
| `situacao` | pendência |
| `evidencia` | 1 embargo(s): TAD JW4PF93W (polígono) |
| `fonte` | IBAMA |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 88928d53-98af-4f2c-be91-abfc0b58e0e1 |
| `chave_criterio` | embargo |
| `tabela` | ref.embargo_ibama |
| `registro_id` | JW4PF93W-- |
| `carga_id` | ibama_embargos:20261103T210432 |
| `classe` | principal |
| `inter_ha` | 16.0573 |
| `fracao_objeto` | 1.0000 |
| `fracao_car` | — |
| `data_imagem` | — |

`detalhes_json`:

| campo | valor |
|---|---|
| `num_tad` | JW4PF93W |
| `ser_tad` | — |
| `data_embargo` | 2026-04-16T11:48:56.000 |
| `area_ha` | 16.0088 |
| `descricao_infracao` | ficam embargadas quaisquer atividades que impeçam ou dificultem a regeneração natural em uma área de 16,0087 situada em reserva legal. |
| `municipio` | Serra do Salitre |
| `uf` | MG |
| `situacao` | ativo |
| `data_desembargo` | — |
| `como` | polígono |

**4. Registro de origem em `ref.embargo_ibama`** (id_embargo = `JW4PF93W--`)

| campo | valor |
|---|---|
| `id_embargo` | JW4PF93W-- |
| `num_tad` | JW4PF93W |
| `ser_tad` | — |
| `seq_tad` | — |
| `data_embargo` | 16/04/2026 11:48 |
| `data_ultima_alteracao` | — |
| `pos_corte_eudr` | True |
| `cod_municipio` | 3166808 |
| `municipio` | Serra do Salitre |
| `uf` | MG |
| `latitude` | -19.2474 |
| `longitude` | -46.5511 |
| `area_ha` | 16.0088 |
| `biomas` | — |
| `descricao_infracao` | ficam embargadas quaisquer atividades que impeçam ou dificultem a regeneração natural em uma área de 16,0087 situada em reserva legal. |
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
| `execucao_id` | 4c51ecf5-f84a-4fff-b0df-49788249b500 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:01 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 1977d67 |

## Alerta DETER confirmado pelo PRODES

**1. Rótulo na ficha** (`MG-3166808-A726F93D7AFF4A0883BFDEA10D64B1F4.html`, CAR `MG-3166808-A726F93D7AFF4A0883BFDEA10D64B1F4`): Desmatamento após 31/12/2020 (EUDR) · ✕ pendência

**2. `diag.criterio`**

| campo | valor |
|---|---|
| `resultado_id` | 0b57d5ac-375a-44ab-947a-0aec7fd84009 |
| `chave` | desmatamento |
| `criterio_ab_s` | — |
| `situacao` | pendência |
| `evidencia` | 8 alerta(s) DETER (73.2 ha no imóvel): 8 confirmado; 1 polígono(s) PRODES após 2020 (77.6 ha no imóvel) |
| `fonte` | INPE DETER e PRODES |
| `aviso` | — |

**3. `diag.evidencia`**

| campo | valor |
|---|---|
| `evidencia_id` | 2c8940db-451c-490e-9412-af2faebeace8 |
| `chave_criterio` | desmatamento |
| `tabela` | ref.alerta_deter |
| `registro_id` | cerrado:21820_curr:6d9f54446f1e |
| `carga_id` | inpe_deter:20261103T210437 |
| `classe` | principal |
| `inter_ha` | 19.0077 |
| `fracao_objeto` | 0.9730 |
| `fracao_car` | — |
| `data_imagem` | 28/08/2025 |

`detalhes_json`:

| campo | valor |
|---|---|
| `camada` | cerrado |
| `classe_deter` | DESMATAMENTO_CR |
| `area_km2` | 0.1953 |
| `satelite` | AMAZONIA-1 |
| `situacao_prodes` | confirmado |
| `anos_prodes` | 2026 |

**4. Registro de origem em `ref.alerta_deter`** (id_alerta = `cerrado:21820_curr:6d9f54446f1e`)

| campo | valor |
|---|---|
| `id_alerta` | cerrado:21820_curr:6d9f54446f1e |
| `camada` | cerrado |
| `gid` | 21820_curr |
| `classe` | DESMATAMENTO_CR |
| `data_imagem` | 28/08/2025 |
| `mes_publicacao` | 01/08/2025 |
| `uf` | MG |
| `cod_municipio` | 3166808 |
| `municipio` | Serra do Salitre |
| `area_km2` | 0.1953 |
| `satelite` | AMAZONIA-1 |
| `sensor` | WFI |
| `carga_id` | inpe_deter:20261103T210437 |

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
| `execucao_id` | 4c51ecf5-f84a-4fff-b0df-49788249b500 |
| `tipo` | demonstracao |
| `iniciada_em` | 09/12/2026 01:01 |
| `comando` | python -m pipeline.prediagnostico --demo |
| `versao_codigo` | 1977d67 |

> **Lacuna desta execução.** Ela foi gravada antes da issue #56: `detalhes_json` não traz `fracao_prodes_posterior`, `fracao_prodes_anterior` nem `uuids_prodes_posterior`, nem `geometria_base`. Rode `python -m pipeline.prediagnostico --demo` e gere de novo para a cadeia chegar ao incremento PRODES.
