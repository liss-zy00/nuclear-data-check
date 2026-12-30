# Medidas nucleares suspeitas
Compara a tabela da IAEA (ENSDF) com a NUBASE2020 e usa a lei do tunelamento alfa (UDL, ajustada nos nucleos par-par) como juiz.
Rodar em ordem: `alfa.py`, `compara.py`, `juiz.py`, `ramos.py` (Python de `../gaia/venv`). Dados em `dados/`, baixados em 30/12/2026.
Dispersao da previsao: 0,17 a 0,21 dex (fator ~1,5). Nucleos impares podem ser mais lentos que a previsao, quase nunca muito mais rapidos.

Achados ate agora:
- **Os-172**: IAEA 0,2% (1971); medidas de 1995 e 2004 dao 1,1-1,4%; NUBASE 1,19%.
- **Pb-191**: NUBASE 0,51% seria ~30 vezes mais rapido que o tunelamento permite; IAEA 0,013% (1974) bate com a previsao. Falta achar de onde vem o 0,51%.
- **Cm-239**: NUBASE 0,0062% dado como medida; ENSDF usa so o limite <0,001% (Qin 2008), que nao confirmou os eventos de 2002.
- **Limites como medida** no arquivo baixado da IAEA (sem o sinal "<"): Pb-196, Cm-239, Rf-254, Fm-244 e outros. Falta conferir um a um.

Origem do 0,51% do Pb-191 (30/12/2026): Cocolios et al. 2010, J. Phys. G 37, 125103 (codigo 10Co13), citado na NUBASE2016 e na 2020, que listam 0,013(5)% (Hornshoj 1974) como "outro valor". Falta ler o texto: https://hal.science/hal-00600787 (aberto, mas o site barra programas; baixar pelo navegador). Teste pelos vizinhos: `pb191.py`.

**Confirmado (30/12/2026): erro de virgula na NUBASE.** Cocolios 2010, Tabela 2 e texto: b_alfa(191Pb, 3/2-) = **0,051(5)%**. NUBASE2016 e NUBASE2020 trazem 0.51 5 com a mesma citacao (10Co13): 10 vezes maior. Conferido no manuscrito aceito (HAL hal-00600787v1), nao na versao final da revista. A IAEA (ENSDF) ainda usa 0,013(5)% (1974). Nenhuma errata encontrada em uma busca rapida.

## Varredura completa (30/12/2026): `varre.py` (5.988 comparacoes com a IAEA) e `soma.py` (soma dos ramos)
**Erros provaveis na NUBASE2020:** Pb-191 (alfa 0,51 -> 0,051%), Hs-264 (0,7 s -> ms; 17He08 nao lido), Pt-182 (B+ 0,962 -> 99,962%), Ho-164 (B+=39 -> B-=39; Q_EC 987 keV < 1022).
**Erros provaveis na IAEA/ENSDF:** Cs-116 B+p 2,8% -> 0,28% (a NUBASE ja avisa); I-113 alfa 3,31e-7 parece fracao, nao % (previsao 1,5e-4%); Os-172 e Pb-191 com valor antigo. Sr-76: ja corrigido na versao de 2024, mas o arquivo baixado traz o velho.
**Sem conclusao:** Ds-271 (NUBASE 144 ms, SF 75%; ENSDF 1,6 ms, alfa 100%), Cm-239 (0,0062% contra <0,001%).
**Descartados:** diferencas por estados trocados ou medidas novas (Rf-261, Tl-179, Db-261, Hg-208 e outros), nao verificadas uma a uma no artigo original.
Aviso com os quatro erros da NUBASE: `aviso_nubase.md`, enviado aos avaliadores em 30/12/2026.
