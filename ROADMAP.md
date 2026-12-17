# GeoWater: roadmap científico

Três trabalhos distintos. Cada um só é declarado concluído com seus critérios de pronto cumpridos.

## Paper I: estudo computacional (em curso, v0.3)
Modelagem geoquímica, transporte reativo, busca inversa de configurações, propagação de incertezas e estabilidade pós-tratamento, com hipóteses falsificáveis para bancada.
- Pronto quando: paper v0.3 publicado no Zenodo (DOI), software congelado na mesma versão, resultados brutos e scripts reproduzíveis.
- Pendências antes do Zenodo: ver `docs/ZENODO_CHECKLIST.md`.

## Paper II: validação experimental (próximo)
Bancada "GeoWater Lab v0.1", exclusivamente experimental, sem consumo humano. Refutar ou confirmar HP1–HP6 (incluindo HP4a/b/c) e calibrar fator de área, expoente de afinidade e cinética da dolomita.
- Matriz inicial: 5 grupos (A controle, B quartzo, C calcita, D dolomita, E calcita+dolomita) x 3 condições de CO2 (10^-3,4; 10^-2,25; 10^-1,5 atm) x 3 réplicas = 45 ensaios.
- Estabilidade: coletas em 0, 1, 6, 24, 72 h e 7 d (Ca, Mg, pH, alcalinidade, carbono inorgânico dissolvido, turbidez, precipitado).
- Ca, Mg e alcalinidade por método analítico adequado (TDS não distingue). Condições enriquecidas em CO2 confinadas ao equipamento.
- Pronto quando: dados medidos importados no GeoWater com relatório de erro simulação x experimento e calibração registrada.

## Paper III: aplicação residencial (futuro)
Durabilidade, segurança sanitária (captação, lixiviação de traços da matriz, biofilme, armazenamento), escalabilidade e viabilidade econômica. Não usar "água mineral natural" (distinção RDC 717/2022, a confirmar com o ADVOCLAUDIO).

## Backlog técnico (v0.3 em diante)
P0 correções científicas
- [x] Posicionar contribuição frente à literatura existente (feito no paper v0.3; revisão sistemática ainda pendente)
- [x] Renomear "robusto" para "aprovado na triagem" e taxas para "taxa de aprovação simulada"
- [x] Separar equilíbrio termodinâmico de cinética de precipitação (HP4a/b/c)
- [x] Teste de convergência espacial (6, 12, 24, 48, 96 células), E11
- [ ] Teste de convergência temporal (passo/duração)
- [ ] Documentar todas as premissas e distribuições de incerteza em tabela única
P1 evolução do modelo
- [ ] Transferência gás-líquido de CO2 com velocidade finita
- [ ] Armazenamento com volume gasoso finito
- [ ] Validação independente dos candidatos da busca inversa (conjunto maior e independente)
- [ ] Cenários alternativos de fechamento do balanço iônico da chuva
- [ ] Comparar previsões com experimentos publicados (Hasson & Bendrihem 2006 etc.)
- [ ] Módulo de custos e balanço de insumos (estequiométrico)
P2 consolidação
- [ ] Otimização multiobjetivo e fronteira de Pareto (estabilidade, CO2, residência, custo/L, incrustação)
- [ ] Dockerfile e lockfile de dependências
- [ ] Importação de dados de bancada e relatório de erro
- [ ] Interface Angular do Studio (pedida na especificação)
- [ ] Benchmark de especiação/IS de Irecê (autorizado, ainda não implementado)

## Decisões que são do PO
Janela-alvo, autoria, licença do software, uso de dados da tese (aguarda autora), parecer do ADVOCLAUDIO sobre limites e nomenclatura.
