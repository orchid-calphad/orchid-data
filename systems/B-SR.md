# B–Sr system

> B–Sr system: 10 accepted literature values (formation 6, invariant reaction 4) and 0 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/B-SR.html · Markdown: https://data.orchid-project.org/systems/B-SR.md

10 accepted literature values from 1 paper(s) (model 10); 0 calculated phase diagram(s).

Data: [JSON](https://data.orchid-project.org/literature/systems/B-SR.json) · [CSV](https://data.orchid-project.org/systems/B-SR.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#B-SR) · [phases (7)](https://data.orchid-project.org/phases/pages/B-SR.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/B-SR.html) · [Markdown](https://data.orchid-project.org/systems/B-SR.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| model | 10 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| invariant reaction | 4 |
| formation | 6 |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/B/B-SR.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/B/B-SR.json)

## Invariant reactions (literature)

Table: Invariant reactions reported in the literature for the B–Sr system (4)

| T (K) | Reaction / phases | Compositions (mole fraction) | Class | Source | Location | Quote |
|---:|---|---|---|---|---|---|
| 1644 | SrB6 + gas = liq1 | SrB6: Sr 0.143; gas: Sr 1; liq1: Sr 0.991 | model | [1] Shang 2007 | Table 4, p. 5, row 11; `ORC-2A72LXSKUT` |  |
| 1388 | SrB6 + β(B) = α(B) | SrB6: Sr 0.143; β(B): Sr 0; α(B): Sr 0 | model | [1] Shang 2007 | Table 4, p. 5, row 12; `ORC-OWXNW27JPO` |  |
| 1050 | liq1 = SrB6 + bcc(Sr) | liq1: Sr 1; SrB6: Sr 0.143; bcc(Sr): Sr 1 | model | [1] Shang 2007 | Table 4, p. 5, row 13; `ORC-6SRCWTFMK7` |  |
| 820 | SrB6 + bcc(Sr) = fcc(Sr) | SrB6: Sr 0.143; bcc(Sr): Sr 1; fcc(Sr): Sr 1 | model | [1] Shang 2007 | Table 4, p. 5, row 14; `ORC-G6VUD2HBMD` |  |

## Formation enthalpies

Literature values in kJ/mol-atom where the per-atom basis is known. DFT columns: the lowest-energy entry at the same composition (Materials Project 2026.04.13, OQMD v1.8; different energy references, never averaged), from [dft_parity.json](https://data.orchid-project.org/literature/dft_parity.json).

Table: Enthalpies of formation, B–Sr system (3)

| Phase | Compound | Value | T (K) | Class | MP DFT (kJ/mol-atom) | OQMD DFT (kJ/mol-atom) | Source | Location | Quote |
|---|---|---:|---:|---|---:|---:|---|---|---|
| SrB6 | [SrB6](https://data.orchid-project.org/compounds/SrB6.html) | -44.8599 kJ/mol-atom | 298.15 | model | -43.455 (mp-aaaaaaji) | -43.529 (oqmd-646494) | [1] Shang 2007 | Table 3, p. 3, row 7; `ORC-ZUWZGFYMV5.e74e14` |  |
| SrB6 | [SrB6](https://data.orchid-project.org/compounds/SrB6.html) | -44.8542 kJ/mol-atom | 298.15 | model | -43.455 (mp-aaaaaaji) | -43.529 (oqmd-646494) | [1] Shang 2007 | Table 3, p. 3, row 5; `ORC-GUMRZLS5M3.f694cf` |  |
| SrB6 | [SrB6](https://data.orchid-project.org/compounds/SrB6.html) | -44.1235 kJ/mol-atom | 298.15 | model | -43.455 (mp-aaaaaaji) | -43.529 (oqmd-646494) | [1] Shang 2007 | Table 3, p. 3, row 8; `ORC-ZNOU27GLZJ.d259b9` |  |

## Other properties

### Formation (3)

Table: Formation, B–Sr system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Entropy of formation; _printed: ΔfS298_ | -0.654745 J/mol-atom/K | 298.15 | SrB6; _alloy: Sr 0.142857_ | model | [1] Shang 2007 | Table 3, p. 3, row 5; `ORC-GUMRZLS5M3.5b057f` |  |
| Entropy of formation; _printed: ΔfS298_ | 0.794177 J/mol-atom/K | 298.15 | SrB6; _alloy: Sr 0.142857_ | model | [1] Shang 2007 | Table 3, p. 3, row 8; `ORC-ZNOU27GLZJ.a0391c` |  |
| Entropy of formation; _printed: ΔfS298_ | -0.762673 J/mol-atom/K | 298.15 | SrB6; _alloy: Sr 0.142857_ | model | [1] Shang 2007 | Table 3, p. 3, row 7; `ORC-ZUWZGFYMV5.89046a` |  |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. Shunli Shang, Tao Wang, Zi-Kui Liu, Thermodynamic modelling of the B–Ca, B–Sr and B–Ba systems, Calphad 31, 286-291 (2007). [doi:10.1016/j.calphad.2006.11.005](https://doi.org/10.1016/j.calphad.2006.11.005)

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Values: thermodynamic and phase-equilibrium values read from the literature (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-literature
- R. Arróyave, J. Saal, D. Shin, ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD) (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-hulls
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work); A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0); B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file.

Version 1, machine-extracted: values were read by language-model readers constrained to quote their source and checked automatically, and the release was then audited on the printed pages by adversarial audits, an independent second review of fit-facing records and a preliminary human review of a frozen sample. Flags such as accepted and ESPEI-ready record screening results, not certification; known issues are listed in the release notes.

```bibtex
@misc{orchid_literature_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Values: thermodynamic and phase-equilibrium values read from the literature}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-literature},
  url       = {https://doi.org/10.5281/zenodo.PENDING-literature},
  note      = {Version 1, machine-extracted}
}

@misc{orchid_hulls_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD)}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-hulls},
  url       = {https://doi.org/10.5281/zenodo.PENDING-hulls}
}

@misc{orchid_data_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID data: umbrella record of the ORCHID datasets}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-orchid-data},
  url       = {https://doi.org/10.5281/zenodo.PENDING-orchid-data},
  note      = {Version 1, machine-extracted}
}
```

---

Derived data CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)): cite ORCHID ([CITATION.cff](https://data.orchid-project.org/CITATION.cff)) and the original sources. Quotes are short excerpts kept so that each value can be checked; they remain under the publishers' copyright and are not relicensed. Source papers, page images and full text are not redistributed. Field reference: [SCHEMA.md](https://data.orchid-project.org/literature/SCHEMA.md). Machine-readable guide: [llms.txt](https://data.orchid-project.org/llms.txt). Found an error? The report link of a value (Markdown: its id, ORC-..., in the Location column) opens a pre-filled GitHub issue, https://github.com/orchid-calphad/orchid-data/issues/new?template=report-value-error.yml&record_id=\<id>, carrying only the record id, source and value; [how to contribute](https://orchid-project.org/contribute/).
