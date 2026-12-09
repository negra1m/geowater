# GeoWater: um motor geoquímico reproduzível para simular a mineralização de águas pluviais por matrizes minerais

Rascunho v0.1 (2026-12-09). Autoria e afiliação a definir pelo PO. Não revisado por pares. Sem dado experimental próprio.

## Resumo

A mineralização de águas pluviais por contato com matrizes minerais é uma rota proposta para água de baixo custo em residências. Falta uma ferramenta aberta que ligue composição da matriz, hidráulica do leito e química da água de forma rastreável e verificável. Apresentamos o GeoWater, um motor em Python sobre PHREEQC (IPhreeqc) com validação de entrada, execução determinística e proveniência completa (versão do motor, hash do banco termodinâmico, hash da entrada). Verificamos o núcleo contra um solver independente do equilíbrio calcita-CO2-H2O em cinco pressões parciais de CO2 (10^-3,5 a 10^-1,5 atm): o pH coincide em até 0,001 unidade e o cálcio total difere de -0,4% a -0,8%. Implementamos coluna reativa unidimensional com limite de equilíbrio e cinética de calcita (Plummer et al., 1978). Não há ainda validação contra dados medidos: a revisão da base brasileira mais próxima (Rodrigues, 2023) mostra que ela não contém química de água efluente. Delimitamos o que o simulador não afirma: potabilidade, segurança sanitária e viabilidade comercial.

## 1. Introdução

Águas pluviais são pouco mineralizadas. A água adquire alcalinidade, Ca e Mg ao percolar rochas carbonáticas, em reação governada por equilíbrio, cinética e disponibilidade de CO2. A hipótese central do projeto é que uma matriz porosa de composição conhecida, sob condições químicas e hidráulicas controladas, produz um perfil mineral previsível (H01 a H04 da especificação v0.1). O trabalho aqui é a camada computacional dessa hipótese; as hipóteses sobre estabilidade, custo e potabilidade (H05 a H07) permanecem fora de escopo.

## 2. Base experimental disponível

Rodrigues (2023, ESALQ/USP) estuda finos de britagem de diabásio/gabro em pilha de campo: granulometria, retenção de água, condutividade hidráulica, carbono e pH de abrasão. Pela leitura do Apêndice e dos capítulos (ficha local, não versionada), a tese não reporta química de solução efluente, área superficial (BET), cinética ou mineralogia quantitativa. Portanto serve para parametrizar hidráulica de pó de rocha máfica, não para calibrar dissolução. Casos de água/rocha carbonática publicados (Gonçalves et al., 2022, Irecê) trazem Ca, Mg, SO4, HCO3 e índices de saturação, mas faltam pCO2, fração granulométrica, área e série temporal, e a rocha contém sulfetos e gipsita; classificamos como parcialmente reproduzíveis (especiação e IS, não cinética). Detalhes em `research/hypotheses/benchmark_candidates.md`.

## 3. Métodos

**Motor.** PHREEQC via IPhreeqc (phreeqpython 1.6.2), banco `phreeqc.dat` com SHA-256 registrado. Decks são gerados a partir de entrada validada (pydantic, esquemas discriminados por modo); texto PHREEQC arbitrário não é aceito.

**Entrada.** Composição em mg/L é convertida para mol/kg de água usando massa molar e densidade da água (Kell, 1975), desprezando a massa dos solutos (água diluída); a conversão fica registrada. O sistema do carbono deve ser definido explicitamente (alcalinidade, C total ou pré-equilíbrio com CO2(g)); dados ausentes não são estimados.

**Modos.** (i) Equilíbrio em lote, com CO2 aberto (pCO2 fixa) ou fechado. (ii) Coluna 1D com N células em série (PHREEQC TRANSPORT), vazão, porosidade, camadas por fração de volume de sólidos; tempo de residência ideal = V·φ/Q. Em equilíbrio o resultado é um limite superior termodinâmico. Na cinética, a calcita dissolve segundo a taxa de Plummer, Wigley e Parkhurst (1978), com termos de H+, H2CO3* e H2O e fator de afastamento do equilíbrio (1-Ω^(2/3)); a área é geométrica (esferas), multiplicada por rugosidade declarada. Dolomita só em equilíbrio; quartzo tratado como inerte (premissa não medida).

**Verificações.** Balanço de massa de Ca, Mg e C entre antes e depois da reação (resíduo relativo < 1e-6); desbalanço de carga reportado; falhas do motor retornam erro sem resultados.

## 4. Verificação

Referência independente: solver em scipy do sistema aberto calcita-CO2-H2O a 25 °C, com atividades de Davies, pares CaHCO3+ e CaCO3(aq) e constantes de Plummer e Busenberg (1982), sem usar PHREEQC. As constantes do PHREEQC diferem ligeiramente (por exemplo, log Ksp da calcita -8,45 no `phreeqc.dat` contra -8,48), o que explica a diferença residual.

| log pCO2 (atm) | pH GeoWater | pH referência | Ca GeoWater (mg/L) | Ca referência (mg/L) | Diferença Ca |
|---|---|---|---|---|---|
| -3,5 | 8,279 | 8,279 | 19,71 | 19,79 | -0,40% |
| -3,4 | 8,214 | 8,214 | 21,30 | 21,39 | -0,41% |
| -2,5 | 7,624 | 7,624 | 43,62 | 43,85 | -0,53% |
| -2,0 | 7,297 | 7,298 | 65,76 | 66,19 | -0,65% |
| -1,5 | 6,971 | 6,972 | 99,98 | 100,79 | -0,81% |

Outros testes: SI da calcita igual a zero no equilíbrio; resultado independente da massa de calcita em excesso; execução repetida idêntica (mesmos hashes); inclinação de log Ca contra log pCO2 em acordo com o solver (0,368 contra 0,370) e acima do valor ideal de 1/3 por efeito de atividade; na cinética, Ca de saída cresce com o tempo de residência e não ultrapassa o equilíbrio. Esses testes verificam a implementação, não a hipótese de que matrizes reais se comportam assim.

## 5. Estudo de caso ilustrativo (não é resultado científico)

Leito de 20 L, porosidade 0,40, vazão 2 L/h (residência 4 h, produção nominal 48 L/dia), camadas 35% calcita, 25% dolomita, 40% quartzo, água de entrada hipotética (Ca 1 mg/L, Mg 0,3 mg/L, pré-equilibrada a 10^-3,4 atm). Com CO2 fechado, a água pluvial tem pouco carbono inorgânico dissolvido e a dissolução se autolimita: pH de saída 9,87 e Ca 4,2 mg/L em equilíbrio. Com CO2 aberto (pCO2 fixa), o equilíbrio é atingido em outro ponto (pH 8,29 e Ca 15,6 mg/L, com contribuição da dolomita). A composição de entrada é incompleta (sem ânions), o que o motor sinaliza como desbalanço de carga. Os números ilustram sensibilidade à condição do CO2, uma decisão de projeto do reator, e não são previsões de desempenho.

## 6. Limitações

Cinética não validada contra experimento; área geométrica subestima a área real; cinética de dolomita e silicatos não implementada; sem incerteza propagada nem otimização; sem pares ionicos de contaminantes ou elementos-traço; sem hidrodinâmica além de escoamento em pistão com dispersão numérica; sem qualquer afirmação sanitária. Dados da tese de Rodrigues estão sob licença TEDE/USP que restringe redistribuição; este repositório cita, não reproduz.

## 7. Próximos passos

(1) Decidir o escopo de rocha (carbonatos ou máficas). (2) Reproduzir a especiação e os IS de Irecê após conferência visual das tabelas. (3) Ensaios de bancada A a F do protocolo, com réplicas, randomização e laudos independentes, sem consumo da água. (4) Calibração da cinética com dados medidos e comparação cega. (5) Parceria com hidrogeoquímica e tratamento de água.

## Referências

- Rodrigues, B. M. (2023). Tese, ESALQ/USP. doi:10.11606/T.11.2023.tde-05062023-144454.
- Gonçalves et al. (2022). Águas Subterrâneas 36(2). doi:10.14295/ras.v36i2.30184.
- Cunha et al. (2022). Geochimica Brasiliensis 36(2). doi:10.21715/GB2358-2812.202236002.
- Plummer, L. N., Wigley, T. M. L., Parkhurst, D. L. (1978). Am. J. Sci. 278, 179-216.
- Plummer, L. N., Busenberg, E. (1982). Geochim. Cosmochim. Acta 46, 1011-1040.
- Parkhurst, D. L., Appelo, C. A. J. (2013). PHREEQC version 3. USGS Techniques and Methods 6-A43.
- Kell, G. S. (1975). J. Chem. Eng. Data 20, 97-105.
