# Mg–Na system

> Mg–Na system: 9 accepted literature values (invariant reaction 8, phase transition 1) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/MG-NA.html · Markdown: https://data.orchid-project.org/systems/MG-NA.md

9 accepted literature values from 1 paper(s) (experimental 5, model 4); 1 calculated phase diagram(s).

Data: [JSON](https://data.orchid-project.org/literature/systems/MG-NA.json) · [CSV](https://data.orchid-project.org/systems/MG-NA.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#MG-NA) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#MG-NA/MgNa-06Zha.json) · [phases (4)](https://data.orchid-project.org/phases/pages/MG-NA.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/MG-NA.html) · [Markdown](https://data.orchid-project.org/systems/MG-NA.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| experimental | 5 |
| model | 4 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| invariant reaction | 8 |
| phase transition | 1 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| MgNa-06Zha.tdb | S. Zhang, Q. Han, Z.-K. Liu, J. Alloys Compd., 419, 91-97(2006). [doi:10.1016/j.jallcom.2005.10.002](https://doi.org/10.1016/j.jallcom.2005.10.002) | `715512f518dab4d902ed3b116783dae6ee3550b790c9a1e4fb11a8a8f8e96e20` | [viewer](https://orchid-project.org/phase-diagrams/#MG-NA/MgNa-06Zha.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/MgNa-06Zha.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/MgNa-06Zha.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| MgNa-06Zha.tdb | 910 | HCP_A3 (x(Na) 0.00326) + LIQUID#2 (x(Na) 0.021) + LIQUID (x(Na) 0.92704) |
| MgNa-06Zha.tdb | 370.8 | HCP_A3 (x(Na) 0) + LIQUID (x(Na) 0.99982) + BCC_A2 (x(Na) 0.99997) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/MG/MG-NA.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/MG/MG-NA.json)

## Invariant reactions (literature)

Table: Invariant reactions reported in the literature for the Mg–Na system (8)

| T (K) | Reaction / phases | Compositions (mole fraction) | Class | Source | Location | Quote |
|---:|---|---|---|---|---|---|
| 1159 | Gas -> liquid1 + liquid2 | Gas: Na 0.8407; liquid1: Na 0.0593; liquid2: Na 0.8858 | model | [1] Zhang 2006 | Table 4, p. 5, row 1; `ORC-CWMTHEBKOG` |  |
| 911 | monotectic: Liquid1 -> hcp(Mg) + liquid2 | Liquid1: Na 0.02 | experimental | [1] Zhang 2006; _cites Mathewson 1906_ | Table 4, p. 5, row 4; `ORC-36SRRWIQLC` |  |
| 911 | monotectic: Liquid1 -> hcp(Mg) + liquid2 | Liquid1: Na 0.021; liquid2: Na 0.986 | experimental | [1] Zhang 2006; _cites Lantratov 1973_ | Table 4, p. 5, row 5; `ORC-OXMLRUGHLF` |  |
| 910 | monotectic: Liquid1 -> hcp(Mg) + liquid2 | Liquid1: Na 0.016; liquid2: Na 0.927 | experimental | [1] Zhang 2006; _cites Klemm 1967_ | Table 4, p. 5, row 6; `ORC-TXIGZUBUMT` |  |
| 910 | monotectic: Liquid1 -> hcp(Mg) + liquid2 | Liquid1: Na 0.021; hcp(Mg): Na 3.300e-4; liquid2: Na 0.927 | model | [1] Zhang 2006 | Table 4, p. 5, row 3; `ORC-YY3HKXANJR` |  |
| 371 | eutectic: Liquid2 -> hcp(Mg) + bcc(Na) | Liquid2: Na 0.9998; hcp(Mg): Na 4.150e-6; bcc(Na): Na 1 | model | [1] Zhang 2006 | Table 4, p. 5, row 7; `ORC-3LQUZJL3A3` |  |
| 371 | eutectic: Liquid2 -> hcp(Mg) + bcc(Na) |  | experimental | [1] Zhang 2006; _cites Klemm 1967_ | Table 4, p. 5, row 9; `ORC-MVFEGFBAMM` |  |
| 371 | eutectic: Liquid2 -> hcp(Mg) + bcc(Na) |  | experimental | [1] Zhang 2006; _cites Mathewson 1906_ | Table 4, p. 5, row 8; `ORC-NU7AS5GGDF` |  |

## Other properties

### Phase transition (1)

Table: Phase transition, Mg–Na system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Phase transition | 1157 K | 1157 | Gas -> liquid2; _Gas: Na 0.97016_ | model | [1] Zhang 2006 | Table 4, p. 5, row 2; `ORC-L4VKNRJ7TI` |  |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. Shengjun Zhang, Qingyou Han, Zi-Kui Liu, Thermodynamic modeling of the Al–Mg–Na system, Journal of Alloys and Compounds 419, 91-97 (2006). [doi:10.1016/j.jallcom.2005.10.002](https://doi.org/10.1016/j.jallcom.2005.10.002)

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
