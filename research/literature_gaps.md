# Lacunas da literatura, licencas e perguntas em aberto (Fase 0)

`[FATO]` = lido na fonte (acesso 2026-12-09); `[VISAO]` = inferencia minha. Detalhes: `papers/rodrigues2023.md`, `hypotheses/benchmark_candidates.md`.

## 1. Lacunas

1. [FATO] Nenhum dado de quimica de efluente de rocha mafica (pH, Ca, Mg, alcalinidade, SO4) na tese de Rodrigues (2023); "drenagem profunda de bicarbonatos: nao houve medicao" (p.83). Sem isso nao ha benchmark de dissolucao a partir da tese.
2. [FATO] Sem area superficial (BET), taxas de dissolucao, nem mineralogia quantitativa da pilha (so fases identificadas, p.23).
3. [FATO] Sem valor numerico de densidade de particulas nem de porosidade total, embora o metodo conste (p.50). Granulometria so da fracao areia; por fracao, so em grafico (Fig. 6, p.51).
4. [FATO] Os tres casos com solucao analisada (Gonçalves et al. 2022) sao rocha carbonatica sulfetada/sulfatada de Irece, nao rocha mafica; sem pCO2/headspace, sem fracao granulometrica dos reatores, sem serie temporal tabelada.
5. [FATO] O unico dado de CO2 elevado (5% na camara) mede carbono do solido, nao solucao (p.68-71).
6. [VISAO] Para rocha mafica/basalto com PHREEQC faltam dados de taxa (pistas nao abertas em `benchmark_candidates.md` item 7). Sem eles o motor pode ser validado em equilibrio e speciacao (calcita-CO2, IS de Irece), nao em cinetica de silicatos.
7. [VISAO] Escopo: o repositorio ja modela calcita/dolomita/quartzo; a tese cobre fisica de meio poroso de um po mafico. A utilidade direta para a quimica de carbonatos e nula; a utilidade para parametros de coluna (Ksat, retencao, densidade) e real mas limitada a um material de campo, nao a um lote controlado.

## 2. Problemas de qualidade dos dados extraidos (precisam de conferencia visual no PDF)

- Tabela 1 (cap.2, p.24): linha "Fresco" partida; CaO/Na2O/K2O/P2O5/LOI do fresco atribuidos por inferencia.
- Tabela 2 (cap.3, p.52): coluna alpha sem rotulo legivel; lida como alpha em kPa-1.
- Apendice A (p.87-89): trincheiras 1 e 2 embaralhadas; nao transcritas.
- Apendice B (p.89-90): densidade global por anel em lista separada das linhas de umidade; pareamento nao confirmado. Cabecalho de unidade da Tabela 3 cap.2 corrompido ("mg. M-3", provavelmente Mg m-3).
- Tabela 3 (cap.2, p.28): trincheira 1 com ganhos de 35-134% destoa das demais.
- Inconsistencias internas da tese: altura da pilha 7 vs 6,5 m; inicio do empilhamento 2016 vs 2017; "profundidade" 1-12 m que na verdade e distancia ao longo da encosta; potenciais do metodo vs Apendice B; natureza das eflorescencias (sulfato de calcio no resumo, sulfato de sodio/tenardita e gipsita no corpo, p.58, 83); formulas estruturais de minerais (p.32) com numeros implausiveis (ex.: Ti 0,834 e Mn 0,854 na augita), nao usadas.
- Gonçalves et al. 2022: Tabela 3 (colunas desalinhadas, atribuicao mineral-amostra duvidosa); Tabela 4a (Mg de I-SJ implausivel; Ca de I-SJ solto em outra linha); unidade de alcalinidade nao confirmada.

## 3. Licencas e condicoes de uso

| Fonte | Condicao registrada | Origem |
|---|---|---|
| Rodrigues (2023), tese USP | Sem licenca Creative Commons. TEDE/USP: uso condicionado a estudo, ensino e pesquisa privados, critica, analise e citacao cientifica; proibida comercializacao, reproducao integral, distribuicao ou exploracao economica sem autorizacao previa, expressa e escrita da autora; autoria e fonte obrigatorias; "Todos os direitos da tese/dissertacao sao de seus autores" | [FATO] pagina TEDE, https://www.teses.usp.br/teses/disponiveis/11/11140/tde-05062023-144454/pt-br.html |
| Gonçalves et al. (2022), Aguas Subterraneas | CC BY 4.0 | [FATO] pagina do artigo (aguassubterraneas.abas.org/asubterraneas/article/view/30184) |
| Cunha et al. (2022), Geochimica Brasiliensis | "Creative Commons Attribution License" (versao nao especificada no PDF) | [FATO] PDF, bloco Copyright |
| phreeqc.dat (USGS) | Dominio publico/uso livre do USGS nao verificado nesta sessao | [VISAO] conferir o aviso do repositorio antes de redistribuir o arquivo; aqui so citei valores |

[VISAO] O dataset `rodrigues2023_basalt.json` transcreve numeros da tese. Citar autoria/fonte e obrigatorio; redistribuir publicamente ou comercialmente e decisao juridica e do Vini (encaminhar ao ADVOCLAUDIO; eu nao dou parecer). Alternativa conservadora: manter o dataset no repositorio privado ate decisao, ou pedir autorizacao escrita a autora/orientador (contato pela pagina TEDE; eu nao contato pessoas).

## 4. Perguntas em aberto

1. O GeoWater vai simular rocha mafica (basalto/diabasio) ou so carbonatos? A tese so ajuda no primeiro caso.
2. Aceita-se um benchmark so analitico (calcita-CO2) mais speciacao de Irece, ou a Fase 0 exige um caso de dissolucao com cinetica? Se exigir, falta fonte (item 1.6).
3. Que banco termodinamico o motor usa (phreeqc.dat, llnl, minteq)? O criterio de aceite do item 1 de `benchmark_candidates.md` depende disso.
4. Alguem conferira visualmente as tabelas ambiguas do PDF (Rodrigues Tab. 1, Tab. 2, Apend. A/B; Gonçalves Tab. 3 e 4)? Sem isso, os campos marcados `flag` nao entram em teste cientifico.
5. Vale pedir a Rodrigues/Azevedo os dados brutos (densidade de particulas, Fig. 6, quimica por camada)? Decisao do Vini.
6. Ha dados abertos de percolado de pilhas de finos de britagem ou de coluna basalto-agua-CO2 (a pesquisar na proxima rodada; nao procurado aqui alem das quatro fontes dadas).

## 5. O que foi procurado e nao achado

- Licenca explicita da tese no PDF: nao ha (busca por licen/creative/direitos/autoriz).
- Valor de densidade de particulas e porosidade total da tese: nao ha no texto extraido.
- Quimica de solucao na tese: nao ha.
- Benchmark de dissolucao de silicato mafico nas fontes dadas: nao ha.
