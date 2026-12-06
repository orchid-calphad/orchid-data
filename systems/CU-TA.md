# Cu–Ta system

> Cu–Ta system: 4 accepted literature values (invariant reaction 3, mixing / partial 1) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/CU-TA.html · Markdown: https://data.orchid-project.org/systems/CU-TA.md

4 accepted literature values from 1 paper(s) (experimental 1, model 1, unspecified 2); 1 calculated phase diagram(s).

Data: [JSON](https://data.orchid-project.org/literature/systems/CU-TA.json) · [CSV](https://data.orchid-project.org/systems/CU-TA.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#CU-TA) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#CU-TA/CuTa-15Liu.json) · [phases (4)](https://data.orchid-project.org/phases/pages/CU-TA.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/CU-TA.html) · [Markdown](https://data.orchid-project.org/systems/CU-TA.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| experimental | 1 |
| model | 1 |
| unspecified | 2 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| invariant reaction | 3 |
| mixing / partial | 1 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| CuTa-15Liu.tdb | X. Liu, W. Huang, Y. Guo, S. Yang, Y. Lu, C. Wang, J. Phase Equilib. Diffus., 36, 28-38(2015). [doi:10.1007/s11669-014-0349-z](https://doi.org/10.1007/s11669-014-0349-z) | `bfd1010edb6219a6f3bc87325d9264ea5ee40ba654974d6357d11795094944e2` | [viewer](https://orchid-project.org/phase-diagrams/#CU-TA/CuTa-15Liu.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/CuTa-15Liu.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/CuTa-15Liu.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| CuTa-15Liu.tdb | 1338.7 | FCC_A1 (x(Ta) 7.000e-5) + LIQUID (x(Ta) 0.01809) + BCC_A2 (x(Ta) 0.99894) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/CU/CU-TA.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/CU/CU-TA.json)

## Invariant reactions (literature)

Table: Invariant reactions reported in the literature for the Cu–Ta system (3)

| T (K) | Reaction / phases | Compositions (mole fraction) | Class | Source | Location | Quote |
|---:|---|---|---|---|---|---|
| 1356.15 | eutectic: Liquid \<-> (Cu) + (Ta) | Liquid: Ta 0; (Cu): Ta 0; (Ta): Ta 1 | unspecified | [1] Liu 2015; _cites Subramanian 1989_ [doi](https://doi.org/10.1007/bf02877637) | Table 3, p. 6, row 1; `ORC-M5R5KZIYLU` |  |
| 1345.15 | eutectic: Liquid \<-> (Cu) + (Ta) | Liquid: Ta 0.012; (Cu): Ta 0; (Ta): Ta 1 | experimental | [1] Liu 2015; _cites Subramanian 1994_ | Table 3, p. 6, row 2; `ORC-TRQ5BHJ5MA` |  |
| 1338.85 | eutectic: Liquid \<-> (Cu) + (Ta) | Liquid: Ta 0.018; (Cu): Ta 0; (Ta): Ta 1 | unspecified | [1] Liu 2015 | Table 3, p. 6, row 3; `ORC-UUAUHF7JDJ` |  |

## Other properties

### Mixing / partial (1)

Table: Mixing / partial, Cu–Ta system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Enthalpy of mixing; _printed: enthalpy of mixing_ | 2.38 kJ/mol (basis unstated) | 3773.15 |  | model | [1] Liu 2015 | p. 7; `ORC-RUB4T2ZARQ` | “The liquid-phase enthalpy of mixing in the Cu-Ta binary system at 3500 C was calculated, as presented in Fig. 5. The calculated value at 50 at.% Ta is 2.38 kJ/mol, which is close to the predicted value of 2 kJ/mol.\[17\]” |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. Xingjun Liu, Wenliang Huang, Yihui Guo, Shuiyuan Yang, Yong Lu, Cuiping Wang, Experimental Investigation and Thermodynamic Calculation of the Phase Equilibria in the Cu-Fe-Ta System, J. Phase Equilib. Diffus. 36, 28-38 (2015). [doi:10.1007/s11669-014-0349-z](https://doi.org/10.1007/s11669-014-0349-z)

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Values: thermodynamic and phase-equilibrium values read from the literature (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-literature
- R. Arróyave, J. Saal, D. Shin, ORCHID-Diagrams: calculated binary phase diagrams (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-diagrams
- R. Arróyave, J. Saal, D. Shin, ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD) (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-hulls
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work); B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0).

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

@misc{orchid_phase_diagrams_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Diagrams: calculated binary phase diagrams}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-phase-diagrams},
  url       = {https://doi.org/10.5281/zenodo.PENDING-phase-diagrams}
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
