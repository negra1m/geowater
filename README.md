# GeoWater

Simulador de mineralização biomimética de águas pluviais. Motor científico em Python sobre PHREEQC (IPhreeqc), com banco de materiais rastreável, execução determinística e testes de referência. Especificação: `GeoWater_Especificacao_Tecnica.pdf` v0.1 (09 dez 2026).

> Pesquisa. Nenhum resultado desta ferramenta indica potabilidade, segurança sanitária, equivalência a água mineral natural ou viabilidade comercial. Nenhum dado medido de bancada existe ainda neste repositório; toda saída é simulada.

## Instalação e comando único

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -e ".[dev]"      # Linux/macOS: .venv/bin/python
.venv/Scripts/python -m geowater simulate examples/calcite.json
```

Testes: `pytest` (unit, scientific, integration).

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
