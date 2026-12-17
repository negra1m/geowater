# GeoWater

Simulador de mineralização biomimética de águas pluviais. Motor científico em Python sobre PHREEQC (IPhreeqc), com banco de materiais rastreável, execução determinística e testes de referência. Especificação: `GeoWater_Especificacao_Tecnica.pdf` v0.1 (09 dez 2026).

> Pesquisa. Nenhum resultado desta ferramenta indica potabilidade, segurança sanitária, equivalência a água mineral natural ou viabilidade comercial. Nenhum dado medido de bancada existe ainda neste repositório; toda saída é simulada.

## Instalação e comando único

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -e ".[dev]"      # Linux/macOS: .venv/bin/python
.venv/Scripts/python -m geowater simulate examples/calcite.json
```

Testes: `pytest` (unit, scientific, integration; 39 testes).

Studio local (API + interface): `python -m geowater serve` e abra http://localhost:8000.

## O que existe (fases da spec)

| Fase | Estado |
|---|---|
| 0 Ciência | Extração da tese Rodrigues (2023) e lacunas em `research/`. A tese não tem química de água efluente: não serve de benchmark de dissolução. |
| 1 Núcleo | CLI + adaptador PHREEQC; equilíbrio, coluna 1D (TRANSPORT) em equilíbrio ou cinética de calcita (Plummer-Wigley-Parkhurst 1978). |
| 2 Benchmark | Calcita-CO2 contra solver independente (scipy). Caso publicado de Irecê: apenas parcialmente reproduzível, não implementado. |
| 3 API e Studio | FastAPI + Studio estático (sem Angular ainda), exportação JSON/CSV. |
| 4+ | Otimização, bancada, calibração e produto: não iniciados. |

## Garantias de projeto

- Dados ausentes são `null`; carbono do sistema nunca é estimado (entrada sem alcalinidade, C ou pré-equilíbrio com CO2 é rejeitada).
- Deck PHREEQC é gerado de entrada validada; texto PHREEQC de usuário nunca é executado. Execução em subprocesso com timeout.
- Cada resultado traz versão do motor, SHA-256 do banco termodinâmico (`phreeqc.dat`), hash da entrada e do deck, conversões de unidade (mg/L para mol/kgw) e verificação de balanço de massa (Ca, Mg, C).
- Falha do motor devolve `failed` com a causa, sem resultados.
- Limites de memória do worker não são aplicados no Windows (só timeout).

## Limitações conhecidas

- Cinética só para calcita; dolomita é apenas de equilíbrio; quartzo tratado como inerte por premissa não medida.
- Área superficial é geométrica (esferas); área BET real não medida.
- Parâmetros de cinética não validados contra dado experimental.
- Dados extraídos da tese (`datasets/rock_samples/` e `research/papers/rodrigues2023.md`) não são versionados: a licença TEDE/USP não permite redistribuição sem autorização; ver `research/literature_gaps.md`.

## Estudo computacional (v0.2)

Resultados, análise e hipóteses para justificar um protótipo (tudo simulado, sem dado medido):

- Paper: `docs/GeoWater_Paper_v0.2.pdf` (fonte `docs/paper.html`).
- Apresentação: `docs/apresentacao.html` (arquivo único; setas ou clique para navegar).
- Cenários prontos no Studio (menu "Cenário do estudo"): `examples/recommended/` (P1 a P3 propostos; R1 e R2 referências da spec).
- Experimentos reproduzíveis: `study/exp_*.py`; resultados brutos em `study/results/*.json`; figuras: `python study/figures.py`.
- Fontes externas com página e data: `research/data_sources.md`.

Principais achados: o CO₂ é o fator limitante; a configuração da spec (chuva atmosférica) reprova na janela exploratória; CO₂ de solo (10^-2,25 a 10^-1,5 atm) leva a 66 a 70% de aprovação sob incerteza ampla; o ganho precipita ao ar (armazenamento selado é requisito). A janela-alvo (Ca 20–60, Mg 5–20 mg/L, pH 6,5–8,5, dureza ≤ 300 mg/L) é proposta do estudo e depende de decisão do PO.

`study/results/e8_pareto_raw_v1_rough1-10.json` é uma busca anterior com incerteza de área mais estreita (fator 1 a 10), mantida como registro; a análise usa `e8_pareto_raw.json` (fator 0,05 a 10).

## Licença
Código: Apache-2.0 (ver `LICENSE`). Texto do paper e figuras em `docs/`: CC BY 4.0, atribuição a Vinícius Perfetti Negrão. Dados derivados da tese de Rodrigues (2023) não fazem parte do repositório e não são cobertos por estas licenças.
