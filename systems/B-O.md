# B–O system

> B–O system: 1 accepted literature values (phase transition 1) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/B-O.html · Markdown: https://data.orchid-project.org/systems/B-O.md

1 accepted literature values from 1 paper(s) (model 1); 1 calculated phase diagram(s). 6 further extracted value(s) not accepted by the reader-agreement checks are only in the JSON/CSV.

Data: [JSON](https://data.orchid-project.org/literature/systems/B-O.json) · [CSV](https://data.orchid-project.org/systems/B-O.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#B-O) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#B-O/BO-23Pha.json) · [phases (7)](https://data.orchid-project.org/phases/pages/B-O.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/B-O.html) · [Markdown](https://data.orchid-project.org/systems/B-O.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| model | 1 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| phase transition | 1 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| BO-23Pha.tdb | D. Pham, F. Gai, J. Rochester, J.H. Dycus, J.M. LeBeau, V.R. Manga, E.L. Corral, J. Am. Ceram. Soc., 106, 3127-40(2023). [doi:10.1111/jace.18958](https://doi.org/10.1111/jace.18958) | `52cca70a9ed43da190c170a7e77b8f7d3647107841981daddb0cc29f9283cc7e` | [viewer](https://orchid-project.org/phase-diagrams/#B-O/BO-23Pha.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/BO-23Pha.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/BO-23Pha.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| BO-23Pha.tdb | 2347.99 | BETA_RHOMBO_B (x(O) 0) + LIQUID (x(O) 5.000e-5) + GAS (x(O) 0.52662) |
| BO-23Pha.tdb | 2059.79 | BETA_RHOMBO_B (x(O) 0) + GAS (x(O) 0.55345) + LIQUID (x(O) 0.59999) |
| BO-23Pha.tdb | 1388 | ALPHA_RHOMBO_B (x(O) 0) + BETA_RHOMBO_B (x(O) 0) + LIQUID (x(O) 0.6) |
| BO-23Pha.tdb | 1060.3 | ALPHA_RHOMBO_B (x(O) 0) + B6O (x(O) 0.14286) + LIQUID (x(O) 0.6) |
| BO-23Pha.tdb | 723 | LIQUID (x(O) 0.6) + B2O3 (x(O) 0.6) + GAS (x(O) 1) |
| BO-23Pha.tdb | 723 | B6O (x(O) 0.14286) + B2O3 (x(O) 0.6) + LIQUID (x(O) 0.6) |
| BO-23Pha.tdb | 723 | LIQUID (x(O) 0.6) + B2O3 (x(O) 0.6) + O2GAS (x(O) 1) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/B/B-O.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/B/B-O.json)

## Other properties

### Phase transition (1)

Table: Phase transition, B–O system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Phase transition | 724 K | 724 | congruent transformation | model | [1] Pham 2023 | p. 7; `ORC-F3FHXPT45D` | “B2 O3 melts congruently at 724 K and becomes a gas at 2134 K.” |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. David Pham, Fangyuan Gai, Jacob Rochester, Joseph H. Dycus, James M. LeBeau, Venkateswara Rao Manga et al., Thermodynamic assessment within the Zr–B–C–O quaternary system, J Am Ceram Soc. 106, 3127-3140 (2023). [doi:10.1111/jace.18958](https://doi.org/10.1111/jace.18958)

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
