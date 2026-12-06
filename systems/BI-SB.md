# Bi–Sb system

> Bi–Sb system: 2 accepted literature values (mixing / partial 2) and 2 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/BI-SB.html · Markdown: https://data.orchid-project.org/systems/BI-SB.md

2 accepted literature values from 1 paper(s) (experimental 2); 2 calculated phase diagram(s). 1 further extracted value(s) not accepted by the reader-agreement checks are only in the JSON/CSV.

Data: [JSON](https://data.orchid-project.org/literature/systems/BI-SB.json) · [CSV](https://data.orchid-project.org/systems/BI-SB.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#BI-SB) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#BI-SB/BiSb-92Feu-LB.json) · [phases (6)](https://data.orchid-project.org/phases/pages/BI-SB.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/BI-SB.html) · [Markdown](https://data.orchid-project.org/systems/BI-SB.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| experimental | 2 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| mixing / partial | 2 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| BiSb-92Feu-LB.tdb | Y. Feutelais, G. Morgant, J.R. Didry, J. Schnitter, Calphad, 16, 111-19 (1992). [doi:10.1016/0364-5916(92)90001-E](https://doi.org/10.1016/0364-5916%2892%2990001-E) | `74acc89f2ec867f03cefaa65b77e6557b26dcaf5a5c20e9488283b76bcffc258` | [viewer](https://orchid-project.org/phase-diagrams/#BI-SB/BiSb-92Feu-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/BiSb-92Feu-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/BiSb-92Feu-LB.json) |
| BiSb-94Oht.tdb | H. Ohtani, K. Ishida, J. Electron. Mater., 23, 747-55(1994). [doi:10.1007/BF02651369](https://doi.org/10.1007/BF02651369) | `fe0ba0f1e0bbfb434e152006f80f079b210f65f1cc2652ce95265a33d5649219` | [viewer](https://orchid-project.org/phase-diagrams/#BI-SB/BiSb-94Oht.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/BiSb-94Oht.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/BiSb-94Oht.json) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/BI/BI-SB.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/BI/BI-SB.json) · [CALPHAD hull BiSb-92Feu-LB](https://data.orchid-project.org/hulls/calphad-sgte/BI/BI-SB--BiSb-92Feu-LB.json)

## Other properties

### Mixing / partial (2)

Table: Mixing / partial, Bi–Sb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Enthalpy of mixing; _printed: enthalpy of mixing_ | 650 J mol-r | 945 |  | experimental | [1] Feutelais 1992 | p. 2; `ORC-JTBINV63CC.cea70a` | “WITTIC and GEHRINC \[59Wit\] and YAZAWAet al. \[SSYaz\] h ave reported a slightly positive deviation at 973 K and 945 K, respectively, with a maximum at about 550 J mol-' \[59Wit\] and 650 J mol-r \[SSYaz\].” |
| Enthalpy of mixing; _printed: enthalpy of mixing_ | 550 J mol-' | 973 |  | experimental | [1] Feutelais 1992; _cites ref. 59Wit_ | p. 2; `ORC-JTBINV63CC.163645` | “WITTIC and GEHRINC \[59Wit\] and YAZAWAet al. \[SSYaz\] h ave reported a slightly positive deviation at 973 K and 945 K, respectively, with a maximum at about 550 J mol-' \[59Wit\] and 650 J mol-r \[SSYaz\].” |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. Y. Feutelais, G. Morgant, J.R. Didry, J. Schnitter, Thermodynamic evaluation of the system bismuth-antimony, Calphad 16, 111-119 (1992). [doi:10.1016/0364-5916(92)90001-e](https://doi.org/10.1016/0364-5916%2892%2990001-e)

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
