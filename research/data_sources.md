# GeoWater: fontes de dados externas para o estudo computacional

Levantamento feito em 2026-12-09 (data de acesso de todas as fontes abaixo, salvo indicação). Escopo: insumos para simulação de mineralização de água pluvial por matrizes minerais. Não usa a tese de Rodrigues 2023.

Convenções: `[FATO]` = visto na fonte aberta; `[CALC]` = conta minha a partir de FATO (a conta está mostrada); `[VISÃO]` = inferência minha; `NÃO VERIFICADO` = não abri a fonte, número não preenchido. Unidades originais preservadas; conversões ficam em coluna separada.

Aviso de uso: as faixas de qualidade de água (seção 4) são janela exploratória, sem valor de parecer jurídico ou sanitário.

---

## 1. Composição química da chuva no Brasil

### 1.1 Três composições candidatas (todas em µeq/L; conversão minha quando a fonte deu µmol/L)

Íons divalentes: µeq/L = 2 x µmol/L `[CALC]`.

| Íon | A. Interior/urbano-agrícola: Araraquara SP, anual (n=21) | B. Costeira urbana: Niterói RJ, bulk, anual | C. Remota: Balbina AM, anual, wet-only |
|---|---|---|---|
| pH (a partir de H+ VWM) | 5,23 `[CALC]` (a fonte dá pH médio 5,5) | 5,92 `[CALC]` | 4,90 (fonte) |
| H+ | 5,9 | 1,2 | 12,6 |
| Na+ | 4,0 | 92,5 | 3,8 |
| K+ | 3,8 | 8,4 | 1,5 |
| NH4+ | 7,8 | 20,4 | 3,7 |
| Ca2+ | 20,2 (fonte: 10,1 µmol/L) | 23,2 | 1,8 |
| Mg2+ | 2,4 (fonte: 1,2 µmol/L) | 22,2 | 1,9 |
| Cl- | 9,5 | 103,2 | 5,2 |
| NO3- | 10,1 | 22,3 | 5,4 |
| SO4 2- | 6,0 (fonte: 3,0 µmol/L) | 35,2 | 3,4 |
| HCO3-/alcalinidade | não medido | não medido | não medido (DIC = 23,4 µM) |
| Soma cátions | 44,1 `[CALC]` | 167,9 `[CALC]` | 25,3 `[CALC]` |
| Soma ânions (medidos) | 25,6 `[CALC]` | 161,0 `[CALC]` (inclui NO2- 0,3) | 14,8 inorgânicos `[CALC]`; ver nota |
| Fecha balanço de carga? | NÃO: cátions excedem em 18,5 µeq/L (~27% do total) | SIM, dentro de ~4% (6,9 µeq/L) | NÃO sem ânions orgânicos; a fonte informa deficit iônico (cátions - ânions) de 5,5 µeq/L anual, já contando orgânicos |

Fontes e páginas:

- **A.** Oliveira, P. L.; Figueiredo, B. R.; Cardoso, A. A. "Rainwater major and trace element contents in Southeastern Brazil: an assessment of a sugar cane region in dry and wet period". J. Braz. Chem. Soc. 23(12), 2012, DOI 10.1590/S0103-50532012001200015. Tabela 1 (p. 2260) e Tabela 2 (p. 2261), em VWM µmol/L. Chuva coletada em Araraquara: período seco/colheita (meados de ago a fim de set/2009, n=7) e úmido/não colheita (meados de jan a fim de fev/2010, n=14); "anual" aqui é a coluna n=21, ou seja, dois blocos curtos de amostragem, não um ano completo. `[FATO]`
  - Por período (µmol/L, seco | úmido): H+ 11,1 | 2,3; Na+ 4,5 | 3,6; NH4+ 5,6 | 19,0; K+ 4,9 | 3,0; Mg2+ 2,1 | 0,7; Ca2+ 13,9 | 7,4; Cl- 7,4 | 11,0; SO4 2- 2,9 | 3,1; NO3- 11,2 | 9,4.
  - Nota: o texto diz "imbalance" de 10,2 µmol/L e atribui a ânions não medidos (HCO3-, orgânicos). Esse 10,2 é a diferença das somas em µmol/L (cátions 32,8 vs ânions 22,6), não em carga; em carga o excesso de cátions é 18,5 µeq/L `[CALC]`. O sinal impresso no texto ("ânions - cátions") parece trocado `[VISÃO]`.
  - Alcalinidade/HCO3- não reportado. `[FATO]`
  - O PDF teve a tabela 1 reconstruída por mim a partir de extração de texto embaralhada; a coluna anual foi conferida pelas razões seco/úmido impressas na própria tabela. Conferir contra o PDF original antes de citar.
- **B.** de Souza, P. A.; de Mello, W. Z. "Major inorganic ions in bulk precipitation from coastal urban and montane atlantic forest sites in southeastern Brazil". Quím. Nova 48(3), e-20250044, 2025 (recebido 2024), DOI 10.21577/0100-4042.20250044. Tabela 2, PDF p. 4: VWM em µeq/L, coletas semanais ago/2008 a ago/2009; coluna "Coastal urban" (Niterói/RJ, n=36). `[FATO]`
  - Outras colunas da mesma tabela: coastal periurban (H+ 1,0; NH4+ 34,8; Na+ 40,3; K+ 10,6; Ca2+ 20,6; Mg2+ 10,7; Cl- 51,0; NO3- 20,0; SO4 2- 27,4; fecha em ~18%: cátions 118,0, ânions 98,8 `[CALC]`); lower montane forest e montane forest (valores menores, no artigo).
  - Ressalva: é precipitação bulk (úmida + seca depositada no funil), não wet-only; NH4+, NO3- e NO2- vêm de estudo anterior dos mesmos autores (nota "a" da tabela). pH VWM reportado no resumo: 5,60 a 5,98 entre os quatro sítios.
  - Na+/Cl- são ~60% dos constituintes inorgânicos molares no sítio costeiro urbano (resumo). `[FATO]`
- **C.** Pauliquevis, T.; Lara, L. L.; Antunes, M. L.; Artaxo, P. "Aerosol and precipitation chemistry in a remote site in Central Amazonia: the role of biogenic contribution". Atmos. Chem. Phys. Discuss. 7, 11465-11509, 2007 (preprint de discussão; versão final não conferida). Tabela 5, p. 11500: VWM em µeq/L, Balbina (~200 km ao norte de Manaus), wet-only, 2 a 3 anos. `[FATO]`
  - Anual / úmida / seca (µeq/L): pH 4,90 / 5,01 / 4,80; H+ 12,6 / 9,7 / 16,0; Na+ 3,8 / 2,4 / 5,6; NH4+ 3,7 / 3,4 / 3,9; K+ 1,5 / 1,1 / 1,9; Mg2+ 1,9 / 1,5 / 2,5; Ca2+ 1,8 / 1,6 / 2,1; Cl- 5,2 / 3,3 / 7,4; NO3- 5,4 / 3,7 / 7,5; SO4 2- 3,4 / 2,0 / 5,1; DIC 23,4 / 21,2 / 24,8 µM.
  - Faixa das amostras individuais (coluna "Range"): pH 4,4 a 5,5; H+ 1,7 a 38; Ca2+ 0,30 a 20; Mg2+ 0,70 a 14; NH4+ 0,27 a 19; Na+ 0,62 a 25; Cl- 0,70 a 29; NO3- 0,40 a 26,9; SO4 2- 0,40 a 27,4.
  - A extração de texto da tabela de ânions orgânicos (acetato, formato, oxalato) ficou ambígua; por isso não recalculei a soma de ânions e uso o deficit iônico publicado.
  - Comparação publicada (Tabela 4, p. 11499): Amazônia estação chuvosa (Andreae et al. 1990), citada de segunda mão, não reaberta.

### 1.2 Outras composições brasileiras úteis (citadas de segunda mão, primárias NÃO abertas)

Tabela 2 de Oliveira et al. 2012 (p. 2261, VWM µmol/L) reproduz dados de outros sítios. Valores abaixo são `[FATO]` do que Oliveira et al. imprimiram, não verificados nas primárias.

| Sítio (primária citada) | Período | H+ | Na+ | NH4+ | K+ | Mg2+ | Ca2+ | Cl- | SO4 2- | NO3- |
|---|---|---|---|---|---|---|---|---|---|---|
| São Paulo centro (Santos et al. 2007, Water Air Soil Pollut. Focus 7, 85; 224 amostras wet-only, jul/2002-jun/2004) | seco | 4,9 | 10,8 | 36,3 | 4,5 | 3,0 | 10,6 | 10,9 | 13,4 | 19,7 |
| idem | úmido | 6,7 | 14,4 | 31,5 | 3,5 | 3,2 | 6,3 | 10,7 | 11,6 | 20,4 |
| Piracicaba (Lara et al. 2001, Atmos. Environ. 35) | seco | 17,4 | 4,2 | 26,0 | 4,5 | 3,1 | 7,8 | 8,4 | 27,4 | 20,6 |
| idem | úmido | 34,0 | 2,1 | 11,6 | 2,1 | 1,9 | 4,3 | 6,0 | 14,8 | 13,8 |

- São Paulo úmido em µeq/L: cátions 75,1, ânions 54,3, excesso de cátions 20,8 `[CALC]`; seco: 83,7 vs 57,4, excesso 26,3 `[CALC]`. Não fecha.
- Santos et al. 2007: resumo (agris.fao.org, registro 65e012637c7033e84bf00bc5) diz 55% das amostras abaixo de pH 5,6 e NH3 como principal neutralizante; texto completo não aberto (sem acesso aberto encontrado). Um resumo de busca atribui VWM H+ 6,27 µmol/L (pH 5,20), NH4+ 32,8, NO3- 20,3, SO4 12,1, Cl- 10,7 µmol/L; não conferi na fonte.
- Piracicaba: H+ alto atribuído por Oliveira et al. a solos tropicais naturalmente ácidos (texto p. 2261).

### 1.3 Leitura e uso

- `[VISÃO]` Para o simulador, A (interior, rica em Ca e NH4, tamponamento de poeira de solo), B (marinha: Na, Cl, Mg altos) e C (remota, diluída, ácida) cobrem três regimes distintos. Só B fecha carga; A e C exigem decidir como tratar a lacuna (ânions orgânicos/HCO3- não medidos). Com pH < 5,6 o HCO3- em equilíbrio com o CO2 atmosférico é da ordem de 1 µeq/L (cálculo meu com constantes de livro que não verifiquei nesta pesquisa), então ele não explica lacunas de 18 a 26 µeq/L; a lacuna provavelmente é de ânions orgânicos/não medidos `[VISÃO]`.
- Os três conjuntos têm metodologias diferentes (wet-only vs bulk, períodos curtos vs 2-3 anos). Não são diretamente comparáveis.
- Só duas fontes com VWM em µeq/L publicado; o restante foi convertido por mim.

---

## 2. Cinética de dissolução: calcita e dolomita (Palandri & Kharaka 2004)

Fonte: Palandri, J. L.; Kharaka, Y. K. "A compilation of rate parameters of water-mineral interaction kinetics for application to geochemical modeling". U.S. Geological Survey Open-File Report 2004-1068, 64 p. PDF aberto: https://pubs.usgs.gov/of/2004/1068/pdf/OFR_2004_1068.pdf (acessado 2026-12-09). Lido integralmente nas partes citadas.

### 2.1 Forma da lei de taxa `[FATO]`

- Eq. (6), p. 4 (taxa por mineral, referida a 25 °C e pH 0, soma sobre mecanismos i e espécies j):
  dm/dt = - SA · Σ_i [ k_i · exp( -E_i/R · (1/T - 1/298,15) ) · Π_j a_ij^n_ij · (1 - Ω^p_i)^q_i ]
- Eq. (7), p. 5 (três mecanismos): termos ácido (a_H+^n1), neutro e básico (a_H+^n3, ordem com sinal negativo), cada um com o fator (1 - Ω^p)^q. Texto da p. 5: termos adicionais podem entrar; "Other mechanisms include those catalyzed by HCO3- (especially the carbonate minerals, which are quantified in terms of either HCO3- or PCO2)".
- Ω = Q/K (índice de saturação). p e q são empíricos; "to a first approximation, unity" por padrão (p. 4); só quantificados para poucos minerais (para magnesita, p = 4,00 e q = 1,00, Pokrovsky & Schott 1999, p. 42). Para calcita e dolomita a tabela NÃO traz p e q, ou seja, vale o padrão 1. `[FATO]`
- Os parâmetros da Tabela 33 foram regredidos com a Eq. (11), isto é, em condições longe do equilíbrio; os autores dizem explicitamente que o termo de afinidade foi omitido na regressão porque Ω tende a zero (p. 6).
- Ressalva da própria fonte (p. 9): as regressões não capturam adsorção de espécies catalisadoras/inibidoras; são "accurate to a first approximation" em pH circum-neutro.
- Forma exata do termo de carbonato (k · P_CO2^n · ...) não está escrita como equação explícita; a nota (d) da Tabela 33 diz "Reaction order n with respect to P(CO2)". `[VISÃO]`: usar rate_carb = k_carb · exp(...) · P_CO2^n · (1 - Ω^p)^q com P_CO2 em atm; unidade de P_CO2 (atm) não está dita na tabela, conferir com o texto antes de implementar.

### 2.2 Parâmetros, Tabela 33 (p. 42), 25 °C, mol m^-2 s^-1 `[FATO]`

Notas da tabela: log k calculado de A e E a 25 °C e pH 0; E = energia de Arrhenius em kJ/mol; n = ordem em H+ (ácido) e em P(CO2) (carbonato).

| Mineral | Ácido: log k / E / n(H+) | Neutro: log k / E | Carbonato: log k / E / n(P_CO2) |
|---|---|---|---|
| Calcita | -0,30 / 14,4 / 1,000 | -5,81 / 23,5 | -3,48 / 35,4 / 1,000 |
| Dolomita sedimentar (desordenada) | -3,19 / 36,1 / 0,500 | -7,53 / 52,2 | -5,11 / 34,8 / 0,500 |
| Dolomita hidrotermal (ordenada) | -3,76 / 56,7 / 0,500 | -8,60 / 95,3 | -5,37 / 45,7 / 0,500 |

- Dados de origem: calcita de Plummer et al. (1978) e Talman et al. (1990); dolomita de Busenberg & Plummer (1982) (p. 41-42).
- O PDF extraído em modo layout embaralhou as duas linhas de dolomita; a atribuição sedimentar (-3,19) / hidrotermal (-3,76) foi confirmada em extração por ordem de fluxo do conteúdo e pelas notas e/f da tabela.

### 2.3 Ordem de grandeza implícita (conta minha, 25 °C, longe do equilíbrio, Ω = 0) `[CALC]`

taxa = k_ac · a_H^n + k_neu + k_carb · P_CO2^n, com k = 10^log k da Tabela 33.

| Caso | Calcita (mol m^-2 s^-1) | Dolomita sedimentar (mol m^-2 s^-1) |
|---|---|---|
| pH 5, P_CO2 = 10^-2 atm | 9,9e-6 | 2,9e-6 |
| pH 7, P_CO2 = 10^-2 atm | 4,9e-6 | 8,1e-7 |
| pH 5, P_CO2 = 10^-3,4 atm | 6,7e-6 | 2,2e-6 |

Dolomita ordenada é cerca de uma a duas ordens de grandeza mais lenta nos termos ácido e neutro (log k -3,76 e -8,60 contra -3,19 e -7,53). São resultados do ajuste do compilado, não medições novas.

### 2.4 Busenberg & Plummer (1982)

- Busenberg, E.; Plummer, L. N. "The kinetics of dissolution of dolomite in CO2-H2O systems at 1.5 to 65 °C and 0 to 1 atm PCO2". Am. J. Sci. 282(1), 45-78, DOI 10.2475/ajs.282.1.45. Registro USGS: https://pubs.usgs.gov/publication/70011818 (sem resumo, sem PDF).
- Texto completo NÃO acessado (AJS exige acesso). **Parâmetros NÃO VERIFICADO. Não preenchi nenhum número.** Só consta, de resumo de terceiros, que a lei de taxa tem três reações paralelas (H+, H2CO3*, H2O) e que n(H+) fica entre 0,5 e 1 (Aquatic Geochemistry, 2007, citando B&P 1982 e Chou et al. 1989; não aberto).

### 2.5 Aviso sobre o termo (1 - Ω)

- Palandri & Kharaka usam q = p = 1 (padrão) para calcita e dolomita. Medição aberta em água do mar (outro regime químico, pH ~8, Ω perto de 1) mostra calcita muito não linear: taxa (g cm^-2 dia^-1) = (7,2 ± 0,6)e-4 · (1 - Ω)^(3,9 ± 0,1), normalizada pela área geométrica (Subhas et al., GCA 170, 2015, resumo p. 51 e Tabela 4 p. 60). `[FATO]` Esse k equivale a ~8,3e-7 mol m^-2 s^-1 (7,2e-4 g cm^-2 d^-1 / 100,09 g/mol, x 1e4 cm^2/m^2 / 86400 s) `[CALC]`, valor que usa massa molar da calcita de memória (100,09) e deve ser conferido.
- `[VISÃO]` O expoente do (1 - Ω) é uma incerteza estrutural a testar na simulação: com q = 1 a taxa perto da saturação fica superestimada em relação a esse resultado.

---

## 3. pCO2 do ar do solo e CO2 atmosférico

### 3.1 CO2 atmosférico (NOAA GML, Mauna Loa) `[FATO]`

- Média anual 2025: **427,35 ppm** (incerteza 0,12 ppm). Arquivo: https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt, criado em 2026-11-19, acessado 2026-12-09. Médias anuais anteriores no mesmo arquivo: 2023 421,08; 2024 424,61. Fração molar em ar seco, µmol/mol. Aviso do arquivo: dados do último ano sujeitos a revisão.
- Média mensal mais recente no arquivo: out/2026 = 426,69 ppm (média) e 429,98 ppm (dessazonalizada). Arquivo: https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt. A ordem das colunas (média, depois dessazonalizada) vem do formato padrão do arquivo, cujo cabeçalho não li por completo.
- Em escala log: 427,35 ppm = 4,27e-4, ou 10^-3,37 `[CALC]`, tomando a fração molar como pressão parcial a 1 atm (aproximação: ignora vapor d'água e a pressão local).

### 3.2 CO2 em ar de solo

Fonte aberta lida: Breecker, D. O.; Sharp, Z. D.; McFadden, L. D. PNAS 107(2), 576-580, 2010 (publicado online 2009), https://pmc.ncbi.nlm.nih.gov/articles/PMC2818962.

- Medido (Fig. 1, solos calcícicos com vegetação nativa, amostras abaixo de 50 cm): "S(z)" abaixo de 1000 ppmV em solos de deserto; picos de ~3000 e ~7000 ppmV na estação de monções (Piñon-Juniper e outro); abaixo de 2500 ppmV em episódios secos e quentes em solos argilosos; valores quentes de estação abaixo de 2500 ppmV mesmo com precipitação média anual > 0,5 m. `[FATO]`
- Derivado de fluxo de CO2 superficial por modelo (Tabela 1; premissas: profundidade de respiração 10 cm em gramíneas e 20 cm em florestas, porosidade 0,4, tortuosidade 0,6, 25 °C): S(z) máx. a mín. em ppmV: gramínea temperada Vertisol 25.700 a 1.620; Mollisol 12.100 a 2.920, 26.700 a 1.670, 9.300 a 1.940; Inceptisol pouco calcário 13.300 a 1.670; gramínea tropical (aluvial) 13.500 a 2.130; gramínea tropical Oxisol 6.200 a 3.010; floresta tropical Oxisol 3.200 a 1.560 e 10.100 a 1.380. `[FATO]` (são saídas de modelo, não medidas de gás do solo.)
- Conversão `[CALC]`: 10^-2 atm = 10.000 ppmV; 10^-1,5 atm = 31.600 ppmV; 1.380 a 26.700 ppmV = 10^-2,86 a 10^-1,57 atm.
- Esse artigo cita Brook et al. (1983) como referência 18 para valores médios de estação de crescimento; Brook et al. 1983 NÃO aberto.

`[VISÃO]` O pedido era "justificar que a água infiltrada atinge 10^-2 a 10^-1,5 atm". Pelo que consegui abrir, a justificativa vale só em parte: 10^-2 atm (10.000 ppmV) cai no extremo superior do derivado de fluxo e é atingido em solos úmidos/de floresta, mas 10^-1,5 atm (31.600 ppmV) fica acima do máximo da Tabela 1 (26.700 ppmV) e muito acima dos 3000 a 7000 ppmV medidos nos solos calcícicos. Uma faixa defensável com esta fonte seria 10^-3 a 10^-2 atm como "típica", com 10^-1,5 como cenário extremo. Recomendo buscar uma segunda fonte (ex.: Brook et al. 1983, Amundson & Davidson) antes de fixar o limite superior. Não achei fonte aberta para a faixa "10^-2 a 10^-1,5" como tal.

---

## 4. Faixas de referência para ÁGUA (exploratório, sem parecer)

### 4.1 Portaria GM/MS nº 888/2021 (Anexo XX da Portaria de Consolidação GM/MS nº 5/2017)

- Texto lido: DOU nº 85, 07/05/2021, Seção 1, p. 127 em diante (cópia: https://ses.sp.bvs.br/wp-content/uploads/2021/05/U_PT-MS-GM-888_040521.pdf). A Portaria 888/2021 substitui o Anexo XX ("passa a vigorar na forma do Anexo", Art. 2º). `[FATO]`
- Padrão organoléptico: Art. 38 remete ao Anexo 11. **Dureza total: VMP 300 mg/L** (Anexo 11, cópia do DOU, PDF p. 26). O Art. 55 dá 24 meses para adequação ao "novo VMP" de dureza. Sódio 200 mg/L, SDT 500 mg/L, cloreto 250 mg/L, sulfato 250 mg/L (mesmo anexo). `[FATO]`
- **pH: não encontrei faixa recomendada no texto do Anexo XX de 888/2021** (busquei "recomenda-se", "9,5", "pH" nos artigos e anexos; pH aparece só em tabelas de desinfecção, frequência de amostragem e monitoramento de manancial). `[FATO]` (ausência no texto lido).
- A faixa **6,0 a 9,5** existia no texto anterior: Art. 39 §1 "Recomenda-se que, no sistema de distribuição, o pH da água seja mantido na faixa de 6,0 a 9,5" (origem PRT MS/GM 2914/2011), no PDF da Portaria de Consolidação 5/2017 (cópia: https://lacen.saude.sc.gov.br/arquivos/PORTARIA_DE_CONSOLIDACAO_No_5_2017.pdf, PDF p. 5). Esse mesmo PDF é híbrido: traz marcas "Redação dada pela PRT GM/MS 888" em algumas tabelas, com dureza 300 mg/L na p. 29 e a versão antiga de 500 mg/L na p. 10. `[FATO]`
- **Redação vigente do pH: NÃO CONFIRMADA.** Não abri o texto consolidado oficial (Saúde Legis/gov.br; a URL gov.br tentada deu 404) nem verifiquei alterações posteriores a 2021. Indício `[VISÃO]`: como o Anexo XX foi integralmente substituído por 888/2021 e o novo texto não repete a recomendação, a faixa 6,0 a 9,5 pode ter saído da norma; confirmar antes de citar. Retificação de 14/06/2021 (DOU nº 109, p. 60) mexe só no Art. 39 §1 (nitrato/nitrito, no texto novo) e no Anexo 13, não em pH nem dureza.
- Não é parecer jurídico. Dúvida de vigência: encaminhar ao ADVOCLAUDIO.

### 4.2 Águas minerais e naturais envasadas

- **RDC nº 274/2005** (Anvisa; texto em https://www.normasbrasil.com.br/norma/resolucao-274-2005_101721.html, consulta por ferramenta de leitura, não reli o texto original): sem limites de pH, dureza, Ca ou Mg para água mineral natural; traz limites máximos de substâncias químicas (ex.: arsênio 0,01 mg/L, nitrato 50 mg/L, cobre 1 mg/L, Tabela 1) e rotulagem para flúor > 1 e > 2 mg/L e sódio > 200 mg/L. Para água adicionada de sais, item 5.3.3 (por 100 mL, como reportado: Ca 25 mg, Mg 6,5 mg) e item 5.3.4 (mínimo 30 mg/L de sais adicionados). Esses últimos valores são do resumo da ferramenta; conferir. `[FATO]` com a ressalva citada.
- **RDC nº 717/2022**: só confirmei de fontes secundárias (Chemlinked; alerta do escritório Demarest) que é a norma de requisitos sanitários de águas envasadas e gelo, resultante da revisão e consolidação da RDC 274/2005 e RDC 316/2019. Texto e cláusula de revogação NÃO ABERTOS; não sei se a RDC 274 segue vigente. NÃO VERIFICADO.
- **Código de Águas Minerais** (Decreto-Lei nº 7.841/1945), Art. 35, IV (classificação química): alcalino-terrosas = compostos alcalino-terrosos equivalentes a no mínimo 0,120 g de CaCO3 por litro; cálcicas: no mínimo 0,048 g de cátion Ca por litro como bicarbonato. Para magnesianas houve conflito: a página da Câmara lida por ferramenta diz 0,30 g de Mg; resumos de busca do capítulo da ANM e de material da USP dizem 0,030 g/L. O valor correto provável é 0,030 g/L, mas **NÃO VERIFICADO** (a fonte primária, planalto.gov.br, não abriu). Fonte: https://www2.camara.leg.br/legin/fed/declei/1940-1949/decreto-lei-7841-8-agosto-1945-416551-normaatualizada-pe.html.
- **Composição real de águas minerais brasileiras** (Bertolo, R.; Hirata, R.; Fernandes, A. "Hidrogeoquímica das águas minerais envasadas do Brasil". Rev. Bras. Geociências 37(3), 515-529, 2007; PDF aberto em repositorio.usp.br/bitstreams/6e12e6a7-8fee-4171-a21f-4e70e3e7e7cc). `[FATO]`
  - 303 marcas, ~50% das 672 concessões de lavra válidas; em geral baixa mineralização (resíduo seco < 100 mg/L) e pH baixo (resumo); ~1/3 com pH < 6,0 e RS < 50 mg/L (p. 517); só 4,5% com pH > 7,0 e RS > 200 mg/L (p. 517); águas do centro e norte com RS < 30 mg/L (resumo).
  - Tabela 2 (p. 519), médias de grupos/fontes (mg/L), só as linhas 1 a 21 que li (a tabela segue além disso): pH 4,66 a 8,24; Ca2+ de 0,36 a 60,12; Mg2+ de 0,15 a 13,12; HCO3- de 3,2 a 579. Exemplos: Bacia Amazônica sedimentos cenozoicos pH 4,66, Ca 0,67, Mg 0,45, HCO3 4,34; Escudo Central pH 4,90, Ca 0,36, Mg 0,15; metassedimentos (Itabirito MG) pH 7,80, Ca 60,12, Mg 12,75, HCO3 98,44, e (Campo Largo PR) pH 7,80, Ca 32,06, Mg 12,41, HCO3 161,22; Fm. Corumbataí SP pH 7,31, Ca 46,11, Mg 13,12, HCO3 236,22. A tabela é grande e foi lida por extração de texto; as linhas citadas foram conferidas uma a uma, mas as extremas são de poucos pontos.
  - Dureza não aparece como coluna; pode-se estimar Ca e Mg em mg/L como CaCO3 `[CALC]`: dureza ≈ 2,497·Ca + 4,118·Mg (fatores estequiométricos que calculei de massas atômicas de memória, conferir). Ex.: Itabirito ≈ 2,497·60,12 + 4,118·12,75 ≈ 203 mg/L como CaCO3.
- Faixa de pH em 45 rótulos (4,51 a 9,92) e faixas de rótulos do RN (Ca 0,6 a 14 mg/L; Mg 0,8 a 11 mg/L): aparecem em resumos de busca (Embrapa final8353.pdf; trabalho de Santiago, UFPB, 2025); NÃO abertos nem conferidos.

---

## 5. Área superficial da calcita e taxa medida

### 5.1 Razão BET / geométrica

Fonte aberta lida: Subhas, A. V.; Rollins, N. E.; Berelson, W. M.; Dong, S.; Erez, J.; Adkins, J. F. "A novel determination of calcite dissolution kinetics in seawater". GCA 170, 51-68, 2015, https://web.gps.caltech.edu/~jess/SubhasGCA2015.pdf. Tabela 2 e texto, p. 56. `[FATO]`

- Calcita Aldrich peneirada a 70-100 µm: área geométrica (eq. 2 do artigo) 0,027 m²/g; Kr-BET 0,085 a 0,150 m²/g conforme a massa de amostra, tendendo a um patamar de ~0,087 m²/g com mais massa; N2-BET 0,536 m²/g; Ar-BET 4,514 m²/g.
- Calcita "homegrown" 300-500 µm: geométrica 0,0057 m²/g; Ar-BET 0,513 m²/g.
- O texto diz que BET com N2/Ar é "2 to 3 orders of magnitude" maior que a geométrica, que Kr é mais confiável para áreas baixas, e interpreta a diferença ~3x entre geométrica e Kr-BET como medida da rugosidade da Aldrich; os autores normalizaram pela geométrica por desconfiarem dos dados de N2 e Ar.
- Razões `[CALC]`: Kr-BET/geométrica (Aldrich, patamar) ≈ 0,087/0,027 ≈ 3,2; N2-BET/geométrica ≈ 20; Ar-BET/geométrica ≈ 167; Ar-BET/geométrica (300-500 µm) ≈ 90.
- Outras fontes (resumos, não conferidas): fator de rugosidade 2,303 para espato de calcita num estudo de precipitação em meio poroso (Frontiers in Water, 2023); GCA (Agrawal et al., Utrecht, 2021) diz que a área reativa costuma ser ligada à área específica por fator "usually between one and three", sem base clara (lido só o resumo de busca); Goldschmidt 2025 (Briolet et al., doi 10.7185/gold2025.28122, resumo aberto lido): dois pós de calcário com áreas BET muito diferentes dissolvem à mesma taxa, porque microporos intragranulares não são atacados; a geométrica aproxima melhor a área reativa, sem a rugosidade.
- `[VISÃO]` Para a incerteza de área: o fator entre "área geométrica" e "área BET" depende do gás adsorvente e da massa da amostra e pode ir de ~1 (esfera lisa) a ~3 (Kr-BET) e a 1 a 2 ordens de magnitude (N2 e Ar); e BET pode superestimar a área reativa. Sugestão: varrer um multiplicador de 1 a 3 como incerteza principal, e tratar 10 a 100 como cenário-limite de BET com microporos. Não achei fonte aberta com distribuição de BET/geométrica para calcita moída de granulometria de brita/areia.

### 5.2 Taxa de dissolução da calcita em pH ~5-8

- Medida de laboratório aberta que li: Subhas et al. 2015 (acima), em água do mar a ~pH 8, k_geom = 7,2e-4 g cm^-2 dia^-1 (~8,3e-7 mol m^-2 s^-1 `[CALC]`) com n = 3,9, normalizada pela geométrica (Tabela 4, p. 60). Regime de força iônica alta e Ω < 1; serve como ordem de grandeza e como alerta sobre o expoente.
- Parâmetros regredidos de dados de Plummer et al. (1978) para pH circum-neutro (neutro: log k = -5,81, ou 1,5e-6 mol m^-2 s^-1; termo ácido -0,30; termo de carbonato -3,48, Tabela 33, p. 42 de Palandri & Kharaka, seção 2). Não são medida independente; a estimativa em pH 5 a 8 está em 2.3 `[CALC]`: ~5e-6 a 1e-5 mol m^-2 s^-1 com P_CO2 = 10^-2 atm.
- Plummer, Wigley & Parkhurst (1978, Am. J. Sci. 278) NÃO aberto. Chou, Garrels & Wollast (1989), Pokrovsky, Golubev & Schott (2005; 2009, Chem. Geol.) NÃO abertos (paywall/403). **Não há aqui medição aberta direta de calcita em pH 5-8 além da água do mar acima; não preenchi valores de memória.**

---

## 6. O que NÃO foi encontrado (resumo)

- Alcalinidade/HCO3- da chuva brasileira: não reportado em nenhum dos três estudos principais.
- Parâmetros de Busenberg & Plummer (1982) e de Pokrovsky et al. 2005/2009: fontes fechadas. Nenhum número preenchido.
- Texto oficial consolidado vigente do Anexo XX (pH): não confirmado; texto da RDC 717/2022: não aberto; limite de Mg da classificação "magnesiana" do Código de Águas Minerais: conflito entre fontes.
- Segunda fonte aberta para pCO2 de solo; Brook et al. 1983 não aberto. 10^-1,5 atm sem sustentação nas fontes abertas lidas.
- Distribuição de BET/geométrica específica para calcita moída de granulometria de brita/areia; taxa medida de calcita em pH 5-8 em água diluída (aberta).
- Fontes primárias de São Paulo centro (Santos et al. 2007) e Piracicaba (Lara et al. 2001): só de segunda mão via Oliveira et al. 2012.

## 7. Limitações de método (para o paper)

- Tabelas de PDF foram extraídas por texto; as de Oliveira 2012 e Pauliquevis 2007 saíram embaralhadas em modo layout e foram recompostas por modo de fluxo de conteúdo, com checagens cruzadas (Palandri Tabela 33: conferida por notas e/f; Oliveira: razões seco/úmido e Tabela 4 de Pauliquevis). Antes de citar em artigo, conferir visualmente nos PDFs.
- Valores `[CALC]` usam constantes de livro de memória (massa molar da calcita, fatores de dureza, constantes do sistema carbonato); marcados onde entram.
- Dados de chuva misturam wet-only e bulk e períodos distintos; não somar nem comparar sem ressalva.
