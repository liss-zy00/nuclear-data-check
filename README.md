# Nuclear data check

**Five entries of NUBASE2020 look like typing errors, one of them off by a factor of 1000.**

NUBASE is the reference table of half-lives and decay modes used across nuclear physics and astrophysics.
This project compares it with ENSDF (through the IAEA file), with its own 2016 edition and with basic physics,
and then goes back to the cited papers for the entries that stand out.

## Findings

The last four were reported to the NUBASE evaluators on 30 December 2026. **Not yet confirmed by them.**

| Nuclide | NUBASE2020 says | Probably should be | Evidence |
|---|---|---|---|
| ²²⁰Np, half-life | 29(11) ns | **29(11) µs** | The cited discovery paper (Zhang et al. 2019) measured 25 (+14/−7) µs, as recorded in [EXFOR](https://www-nds.iaea.org/nrdc/exfor-master/entry/s/s0209.txt) and ENSDF |
| ¹⁹¹Pb, α branch | 0.51(5) % | **0.051(5) %** | Table 2 and text of the paper it cites (Cocolios et al. 2010, [accepted manuscript](https://hal.science/hal-00600787)); tunnelling law also excludes 0.51 % |
| ²⁶⁴Hs, half-life | 0.7(3) s | **0.7(3) ms** | NUBASE2016 has 540 µs, ENSDF ~0.8 ms. The cited 2017 paper was not read |
| ¹⁸²Pt, β⁺ branch | 0.962 % | **99.962 %** | The branches must add up to 100 % |
| ¹⁶⁴Ho, second mode | β⁺ = 39 % | **β⁻ = 39 %** | NUBASE2016 has β⁻ = 40 %; the 987 keV available is below the 1022 keV that β⁺ needs |

The ¹⁹¹Pb value is also in NUBASE2016. A quick search found no published erratum.

**Good news:** apart from these, the table holds up. None of the 3 914 decays with a stated intensity violates
energy conservation, using NUBASE's own masses.

**In ENSDF / the IAEA file:** ¹⁷²Os and ¹⁹¹Pb still carry older α branches; the ¹¹³I α branch looks like a fraction
read as a percentage; the downloaded file drops "<" signs, so some limits look like measurements.

**Unresolved:** ¹⁸⁵Pt and ¹⁵⁹Hf, where ENSDF suggests another state or a smaller α branch; ¹⁷⁶Ir, which decays by α about 17 times faster than its neighbours suggest; ²⁷¹Ds and ²³⁹Cm, where the two tables disagree and neither is clearly wrong.

## Find what you need

| You want | Go to |
|---|---|
| Any nuclide, NUBASE next to ENSDF (5 988 comparisons) | [`results/all_comparisons.csv`](results/all_comparisons.csv) |
| α branches and half-lives in both tables | [`results/alpha_two_tables.csv`](results/alpha_two_tables.csv) |
| Fit of the α tunnelling law, 207 even-even nuclides | [`results/alpha_even_even.csv`](results/alpha_even_even.csv) |
| The message sent to the evaluators | [`notice_to_evaluators.md`](notice_to_evaluators.md) |

Columns of `all_comparisons.csv`: `nome` nuclide, `modo` quantity (`meia-vida` = half-life in seconds, otherwise the
decay mode in %), `iaea`, `nubase` values, `u_` uncertainties, `linha` the NUBASE text, `razao` NUBASE / IAEA.

## How it works

1. **Two tables side by side** (`code/varre.py`): ratios close to 10, 100 or 1000 suggest a decimal slip or a wrong unit.
2. **Sums** (`code/soma.py`): decay branches must add up to 100 %.
3. **Energy** (`code/coerencia.py`): a decay needs energy to happen. `code/teste_coerencia.py` plants errors to prove the check works.
4. **Editions** (`code/edicoes.py`): modes and half-lives that jump between 2016 and 2020.
5. **Tunnelling law** (`code/alfa.py`, `juiz.py`, `ramos.py`): α decays far faster than the law allows are suspect.
   The law predicts even-even half-lives within a factor of ~1.6.

A flag is only a reason to look. Most came from new measurements or from excited states swapped between tables,
and were dropped without reading every original paper.

## Reproduce

Put these in `dados/`, then run `python code/alfa.py`, `compara.py`, `juiz.py`, `ramos.py`, `varre.py`, `soma.py`,
`coerencia.py` and `edicoes.py` from the repository root (Python 3, numpy, pandas). Code comments are in Portuguese.

| File | Source |
|---|---|
| `nubase2020.txt` | `nubase_4.mas20.txt`, [AMDC](https://www-nds.iaea.org/amdc/) |
| `nb2016.txt` | NUBASE2016, same site |
| `ground_states.csv` | [IAEA LiveChart API](https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html), ground states |

## Limits

- Independent work, not peer reviewed.
- Isomers are only covered by the energy, sum and edition checks.
- Errors that keep both tables equal and physically possible cannot be seen.

## Cite and reuse

See [CITATION.cff](CITATION.cff). Code under the [MIT licence](LICENSE). Please also cite NUBASE2020
(Kondev et al. 2021, Chin. Phys. C 45, 030001) and ENSDF.
