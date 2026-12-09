# Candidatos a benchmark para o motor PHREEQC (Fase 0)

`[FATO]` = lido na fonte; `[VISAO]` = inferencia minha. Acesso: 2026-12-09. Paginas da tese = pagina fisica do `tese.pdf` (impressa = p.-1).

Pergunta: que casos publicados o motor poderia reproduzir, e com que honestidade?

## Ranking

| # | Caso | Veredito | Por que |
|---|---|---|---|
| 1 | Equilibrio calcita-CO2 (analitico, independente de artigo) | Reproduzivel | Solucao fechada com constantes termodinamicas; sem dado de artigo |
| 2 | Gonçalves et al. 2022, reatores fechados, speciacao e IS (Tabela 4) | Parcialmente | Quimica de solucao completa (12 casos), mas rocha nao e calcita pura, ha sulfatos/sulfetos e sem pCO2/area superficial/fracao granulometrica dos reatores |
| 3 | Gonçalves et al. 2022, evolucao 24 h vs 126 d (Ensaios I-III) | So qualitativo | Sem serie temporal em tabela; cinetica nao calibravel |
| 4 | Cunha et al. 2022 (Geochimica Brasiliensis), pH de pasta | So faixa de sanidade | Sem quimica de solucao; so pH de pasta e ABA |
| 5 | Rodrigues 2023 cap.4, camara 5% CO2 | Nao | So C elementar do solido; sem solucao, sem agua adicionada, sistema fechado nao descrito |
| 6 | Rodrigues 2023 cap.2, balanco geoquimico Ca/Mg | Nao | Sem efluente; tabela com sinais de inconsistencia |

## 1. Benchmark analitico: calcita em equilibrio com CO2(g) (sistema aberto, 25 C)

Sistema: agua pura + calcita + CO2(g) a pCO2 fixa, 25 C, 1 atm. Equacoes: Ksp = a(Ca2+) a(CO3 2-); CO2(aq) = KH pCO2; K1, K2; Kw; balanco de carga 2[Ca] + [H] = [HCO3] + 2[CO3] + [OH].

Constantes usadas (arquivo oficial `phreeqc.dat` do USGS, https://raw.githubusercontent.com/usgs-coupled/phreeqc3/master/database/phreeqc.dat, lido 2026-12-09): log Ksp calcita = -8,45 (linha 971; deriva de Plummer & Busenberg 1982 / Ellis 1959 segundo o comentario do arquivo); log KH(CO2) = -1,468 (linha 1215); log K2 = -10,329 (CO3-2 + H+ = HCO3-, linha 236); log K1 = -6,352 (derivado: log K(CO3-2 + 2H+ = CO2 + H2O) = 16,681, linha 243, menos 10,329). [FATO] valores do arquivo. Isto garante consistencia com o motor, mas NAO e verificacao independente das constantes: a independencia esta na solucao analitica, nao no banco de dados. Verificar constantes tambem em Plummer & Busenberg (1982, Geochim. Cosmochim. Acta 46:1011-1040) [nao aberto].

Solucao numerica propria (script `research/hypotheses/calcite_co2_analytic.py`, bissecao na carga; ideal = coeficientes de atividade 1; Davies = A 0,5085; ignora pares ionicos CaHCO3+ e CaCO3(aq), que PHREEQC inclui, e portanto Davies subestima Ca em ~alguns %):

| pCO2 | modo | pH | Ca (mmol/L) | Ca (mg/L) | HCO3 (mmol/L) |
|---|---|---|---|---|---|
| 10^-3,5 atm | ideal | 8,271 | 0,455 | 18,2 | 0,892 |
| 10^-3,5 atm | Davies | 8,289 | 0,497 | 19,9 | 0,972 |
| 4,2e-4 atm (420 ppm) | ideal | 8,189 | 0,499 | 20,0 | 0,982 |
| 4,2e-4 atm | Davies | 8,208 | 0,547 | 21,9 | 1,074 |
| 10^-2 atm | ideal | 7,273 | 1,422 | 57,0 | 2,839 |
| 10^-2 atm | Davies | 7,306 | 1,654 | 66,3 | 3,299 |
| 0,05 atm (5%, camara da tese) | ideal | 6,807 | 2,429 | 97,4 | 4,856 |
| 0,05 atm | Davies | 6,850 | 2,954 | 118,4 | 5,902 |
| 1 atm | Davies | 6,008 | 9,001 | 360,8 | 18,001 |

[FATO] sao resultados do meu calculo com as constantes acima, nao medicoes. [VISAO] criterio de aceite sugerido: PHREEQC (database phreeqc.dat) deve reproduzir pH e Ca do modo Davies a menos de ~5-10% (diferenca esperada por pares ionicos e modelo de atividade); desvio maior indica erro de setup do motor. Valores de livro-texto para pCO2 ~10^-3,5: Ca ~0,5 mmol/L e pH ~8,3 em agua pura saturada com calcita; [VISAO] coerente com a tabela, mas citar e conferir em livro (Appelo & Postma, *Geochemistry, Groundwater and Pollution*; Stumm & Morgan, *Aquatic Chemistry*) [nao abertos nesta sessao, valores de memoria]. Alternativa verificavel: exemplos oficiais do manual PHREEQC v3 (Parkhurst & Appelo 2013, USGS TM 6-A43) [nao aberto].

Interesse para a tese: a camara de carbonatacao usou 5% CO2 (tese p.69); a linha 0,05 atm da tabela acima da o equilibrio com calcita nessa pCO2, util como sanidade qualitativa (pH ~6,8-6,9, Ca ~100-120 mg/L se houvesse equilibrio com calcita em agua livre; o experimento nao mediu solucao).

## 2. Gonçalves et al. (2022), Aguas Subterraneas 36(2) e-30184 (reatores fechados)

Fonte: https://doi.org/10.14295/ras.v36i2.30184 (PDF: aguassubterraneas.abas.org/asubterraneas/article/download/30184/19468). Licenca CC BY 4.0 declarada na pagina do periodico [FATO]. Acessivel e lido na integra.

Condicoes disponiveis [FATO] (Tabela 2, p.5 do artigo; texto pp.4-5): rocha carbonatica da Formacao Salitre (Bacia de Irece, BA), 4 amostras (M, S, SJ, P); agua ultrapura; HDPE 500 mL / 1000 mL; temperatura ambiente do laboratorio 21,8-27,9 C; Ensaio I: 300 mL / 100 g (3:1), 24 h, 200 rpm; Ensaio II: 300 mL / 100 g, agitacao 5 min/dia, 126 dias ate CE estabilizar (+2 semanas de confirmacao); Ensaio III: 400 mL / 1020 g (1:3), mesmo regime. Filtracao 0,45 um; analises: Ca, Mg, Na, K, Fe, Ba, Cu, Zn, Pb (ICP-MS), HCO3/alcalinidade, SO4, S2-, Cl (<1 mg/L), F, pH, ORP, CE, STD. IS calculado com PHREEQC pelos autores (Parkhurst & Appelo 2013).

Dados de solucao que podem ser alvo [FATO] (Tabela 4a/b/d do artigo, mg/L salvo pH; resumo, 12 casos):

| Ensaio / amostra | pH | Ca | Mg | SO4 | HCO3 | IS calcita | IS dolomita | IS gipsita |
|---|---|---|---|---|---|---|---|---|
| I M | 7,88 | 15,10 | 2,46 | 26,70 | 21,80 | -1,00 | -2,47 | -2,60 |
| I S | 7,34 | 71,70 | 2,97 | 135,0 | 8,50 | -1,38 | -3,82 | -1,42 |
| I P | 7,44 | 6,91 | 1,90* | 5,50 | 19,40 | -1,78 | -3,80 | -3,55 |
| II M | 7,95 | 245,0 | 64,40 | 608,1 | 58,60 | 0,43 | 0,62 | -0,60 |
| II S | 7,98 | 118,0 | 31,30 | 350,0 | 61,70 | 0,26 | -0,28 | -0,98 |
| II SJ | 8,23 | 25,70 | 18,90 | 61,30 | 87,10 | 0,15 | 0,51 | -2,15 |
| II P | 8,29 | 27,80 | 15,00 | 77,30 | 71,86 | 0,15 | 0,38 | -2,02 |
| III M | 8,13 | 653,0 | 216,0 | 2300 | 65,10 | 0,81 | 1,48 | -0,05 |
| III S | 8,05 | 687,0 | 108,0 | 1635 | 145,0 | 1,17 | 1,87 | -0,00 |
| III SJ | 8,40 | 77,40 | 80,60 | 388,3 | 166,0 | 0,86 | 2,08 | -1,18 |
| III P | 8,10 | 148,0 | 84,10 | 461,1 | 231,0 | 0,96 | 2,03 | -0,89 |

(*) Linhas Ensaio I-SJ (Ca 7,12; Mg 20,4?) e I-P (Mg 1,90) tem extracao de tabela desalinhada; o Mg de I-SJ (20,4) e implausivel frente ao Ensaio II (18,9) e deve ser conferido no PDF. Na, K e metais-traco tambem estao na tabela (nao reproduzidos aqui). Unidade da alcalinidade/HCO3 (mg/L como HCO3 ou CaCO3) nao confirmada na extracao.

Veredito honesto: [VISAO] **parcialmente reproduzivel**.
- Reproduzivel: teste de speciacao/IS. Dada a solucao analisada (pH, Ca, Mg, Na, K, alcalinidade, SO4, F, T~25 C), o motor deve devolver IS calcita/dolomita/gipsita proximos da Tabela 4d (os autores usaram PHREEQC; banco de dados nao informado, o que limita a comparacao exata). Isso testa o banco termodinamico e a speciacao, NAO a dissolucao.
- Nao reproduzivel hoje: dissolucao cinetica. Faltam: pCO2/ar no headspace (reatores HDPE fechados com ar, volume livre nao informado); fracao granulometrica dos reatores (o artigo descreve moagem em varias fracoes, mas nao diz qual foi usada nos ensaios; `Tabela 2` so da razao agua:rocha, massa e tempo); area superficial; composicao mineral inequivoca por amostra; oxidacao de sulfetos (fornece SO4 e acidez, exige O2); presenca de gipsita/barita/sulfetos como fontes de Ca e SO4 (os proprios autores atribuem altos Ca e SO4 a gipsita ou oxidacao de sulfetos); serie temporal so graficada, nao tabelada.
- Alerta de dado: Tabela 3b (percentuais minerais) e 3a (rocha total) saiu com colunas desalinhadas na extracao; atribuicao amostra-mineral nao confiavel sem abrir o PDF visualmente (ex.: calcita 85,61% e dolomita 68,72% aparecem em colunas cuja ordem contradiz a composicao CaO/MgO da Tabela 3a). Nao usar as composicoes minerais sem conferencia visual.
- [VISAO] Melhor amostra para tentar: Ensaio II/III de SJ e P (pouco sulfato) ou o Ensaio I (baixa forca ionica, regime nao-equilibrio, pH 7,3-7,9) como teste de "undersaturated at 24 h". A amostra com calcita dominante precisa de conferencia de coluna.

Fonte relacionada (Cunha et al. 2022): ver item 4.

## 3. Evolucao temporal 24 h vs equilibrio (mesmo artigo)

[FATO] Ensaio I (24 h) fica subsaturado em calcita (IS -1,00 a -1,78); Ensaios II e III (126 d) ficam proximos ou acima do equilibrio (IS 0,15 a 1,17) (Tabela 4d). [VISAO] E uma tendencia qualitativa util como teste de forma (o motor deve mostrar subsaturacao a curto tempo e aproximacao do equilibrio a longo), nao um alvo quantitativo, pois nao ha serie com tempos e a cinetica depende de area superficial desconhecida.

## 4. Cunha, Gonçalves & Cruz (2022), Geochimica Brasiliensis 36:e-22002

Fonte: https://doi.org/10.21715/GB2358-2812.202236002 (PDF geobrasiliensis.org.br/geobrasiliensis/article/download/691/710), acesso OK, licenca "Creative Commons Attribution License" (texto do PDF, copyright) [FATO]. Mesmas rochas de Irece. Dados: pH de pasta com agua destilada, 60 e 200 mesh, razoes 1:1 (20 mL/20 g) e 1:2 (5 mL/10 g), agitacao 10 min; faixa observada pH 7,38-8,93; medias 8,14-8,51 (Tabela 4); ABA (potencial de neutralizacao/acido). [VISAO] So serve como faixa de sanidade (pH de calcita em agua com pouco CO2 costuma ficar proximo de 8-9); sem quimica de solucao nao ha como calibrar, e pH de pasta e dependente de pCO2 e tempo nao controlados. Veredito: nao e benchmark reproduzivel.

## 5. Rodrigues (2023), cap.4: camara de carbonatacao

[FATO] 5% CO2, 23 C, 65% UR, 18 ciclos, 140 g <0,6 mm, aneis PVC fechados (p.68-69); medicoes: C elementar do primeiro cm do anel (0,057% fresco, 0,046% intemperizado em media, p.71) e pH de abrasao (p.73-74). Nao mede solucao nem informa agua adicionada. Veredito: **nao reproduzivel** como benchmark de motor aquoso; no maximo comparacao qualitativa de direcao (dissolucao de carbonatos primarios sob pCO2 alta) e sanidade com a tabela do item 1.

## 6. Rodrigues (2023), cap.2: balanco geoquimico

[FATO] Perdas/ganhos relativos por Ti imovel (Tabela 3, p.28), sem efluente, sem tempo de residencia medido. T1 mostra "ganhos" de 35-134% em todos os elementos, destoando de T2-T4 (-16% a +79%) [possivel erro de tabela]. Veredito: **nao** como benchmark; no maximo limite de ordem de grandeza.

## 7. Benchmark de dissolucao de basalto/mafico: nada achado nas fontes dadas

[FATO] Nenhuma das quatro fontes (tese, 2 artigos de Irece, nem outras) fornece quimica de efluente de rocha mafica com taxas. [VISAO] Pistas para a proxima rodada de pesquisa (NAO abertas, de memoria, conferir antes de usar): compilacao de taxas de dissolucao de silicatos Palandri & Kharaka (2004, USGS OFR 2004-1068); dissolucao de vidro/basalto de Gislason & Oelkers (2003, GCA 67:3817); experimentos de olivina/basalto em fluxo de Wolff-Boenisch et al. Registrar como lacuna, nao como achado.
