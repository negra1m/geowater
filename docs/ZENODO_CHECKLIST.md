# Checklist para depositar o Paper I no Zenodo

Depósito é publicação pública e o registro (DOI) é permanente. Só o PO faz.

Decisões do PO antes de enviar
- [ ] Autoria e afiliação (CITATION.cff e metadados do Zenodo hoje têm "Vinicius Negrão, Few Company" como placeholder).
- [ ] Licença do software (pyproject.toml está `UNLICENSED`; sem licença o Zenodo ainda aceita, mas ninguém pode reutilizar) e licença do texto (sugestão: CC BY 4.0).
- [ ] Janela-alvo mantida como "proposta exploratória" (já assim declarada no texto).
- [ ] Autorização da autora da tese: o paper NÃO redistribui dados da tese (verificado: nenhum arquivo rastreado deriva dela; só a citação). Pode publicar sem a autorização, desde que isso continue valendo.
- [ ] ADVOCLAUDIO: limite de dureza e pH da Portaria 888/2021 e a nomenclatura da RDC 717/2022 (hoje marcados "a confirmar").
- [ ] Conferência visual das tabelas de chuva (Oliveira 2012; Pauliquevis 2007).
- [ ] Ler o texto integral de Sanchez Rendon et al. (2025) e Hasson & Bendrihem (2006) antes de afirmar comparações.

Passos técnicos (depois das decisões)
1. Mesclar o PR na main e criar a tag `v0.3.0`.
2. Zenodo: conectar o GitHub e publicar a release (gera o DOI do software), ou enviar manualmente `docs/GeoWater_Paper_v0.3.pdf` + o zip da tag.
3. Tipo do depósito: preprint (texto) e software (código), ligados por "is supplemented by".
4. Registrar o DOI no CITATION.cff e no README.
