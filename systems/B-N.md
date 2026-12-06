# B–N system

> B–N system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/B-N.html · Markdown: https://data.orchid-project.org/systems/B-N.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#B-N/BN-19Sri.json) · [phases (9)](https://data.orchid-project.org/phases/pages/B-N.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/B-N.html) · [Markdown](https://data.orchid-project.org/systems/B-N.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| BN-19Sri.tdb | S. Sridar, R. Kumar, K.C. Hari Kumar, Calphad, 65, 298-98(2019). [doi:10.1016/j.calphad.2019.03.008](https://doi.org/10.1016/j.calphad.2019.03.008) | `d5a7851e9945cdc071180b8d025bb632d06295b3f371ac558440383008e45f06` | [viewer](https://orchid-project.org/phase-diagrams/#B-N/BN-19Sri.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/BN-19Sri.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/BN-19Sri.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| BN-19Sri.tdb | 2777.04 | ION (x(N) 0.01663) + BN_BK (x(N) 0.5) + GAS (x(N) 0.99963) |
| BN-19Sri.tdb | 2344.76 | BETA_RHOMBO_B (x(N) 0) + ION (x(N) 0.00363) + BN_BK (x(N) 0.5) |
| BN-19Sri.tdb | 1855.12 | BN_BK (x(N) 0.5) + BN_B3 (x(N) 0.5) + GAS (x(N) 1) |
| BN-19Sri.tdb | 1855.12 | BN_BK (x(N) 0.5) + BN_B3 (x(N) 0.5) + N2GAS (x(N) 1) |
| BN-19Sri.tdb | 1855.12 | BETA_RHOMBO_B (x(N) 0) + BN_BK (x(N) 0.5) + BN_B3 (x(N) 0.5) |
| BN-19Sri.tdb | 1388 | BETA_RHOMBO_B (x(N) 0) + ALPHA_RHOMBO_B (x(N) 0) + BN_B3 (x(N) 0.5) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/B/B-N.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/B/B-N.json) · [CALPHAD hull BN-96Kas-LB](https://data.orchid-project.org/hulls/calphad-sgte/B/B-N--BN-96Kas-LB.json)

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Diagrams: calculated binary phase diagrams (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-diagrams
- R. Arróyave, J. Saal, D. Shin, ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD) (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-hulls
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0); the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work).

Version 1, machine-extracted: values were read by language-model readers constrained to quote their source and checked automatically, and the release was then audited on the printed pages by adversarial audits, an independent second review of fit-facing records and a preliminary human review of a frozen sample. Flags such as accepted and ESPEI-ready record screening results, not certification; known issues are listed in the release notes.

```bibtex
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
