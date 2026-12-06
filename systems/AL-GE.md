# Al–Ge system

> Al–Ge system: 0 accepted literature values (none) and 3 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/AL-GE.html · Markdown: https://data.orchid-project.org/systems/AL-GE.md

0 accepted literature values from 0 paper(s); 3 calculated phase diagram(s). 4 further extracted value(s) not accepted by the reader-agreement checks are only in the JSON/CSV.

Data: [JSON](https://data.orchid-project.org/literature/systems/AL-GE.json) · [CSV](https://data.orchid-project.org/systems/AL-GE.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#AL-GE) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#AL-GE/AlGe-06Isl.json) · [phases (5)](https://data.orchid-project.org/phases/pages/AL-GE.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/AL-GE.html) · [Markdown](https://data.orchid-project.org/systems/AL-GE.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| AlGe-06Isl.tdb | F. Islam, A.K. Thykadavil, M. Medraj, J. Alloys Compd., 425, 129-39(2006). [doi:10.1016/j.jallcom.2006.01.050](https://doi.org/10.1016/j.jallcom.2006.01.050) | `269b3ee97d6941079bf095461b59721305970b3b2b70022f5c1e5ad0c1bfbf55` | [viewer](https://orchid-project.org/phase-diagrams/#AL-GE/AlGe-06Isl.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/AlGe-06Isl.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/AlGe-06Isl.json) |
| AlGe-79Ans-LB.tdb | I. Ansara, J.P. Bros, M. Gambino, Calphad, 3, 225-33(1979). [doi:10.1016/0364-5916(79)90006-3](https://doi.org/10.1016/0364-5916%2879%2990006-3) | `325d0fdf39329c3f3cf4d4e8d258e8be5ac8d6cf68d0a12d7c14833b57fb3e68` | [viewer](https://orchid-project.org/phase-diagrams/#AL-GE/AlGe-79Ans-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/AlGe-79Ans-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/AlGe-79Ans-LB.json) |
| AlGe-96Sri.tdb | S. Srikanth, D. Sanyal, P. Ramachandrarao, Calphad, 20, 321-32(1996). [doi:10.1016/S0364-5916(96)00034-X](https://doi.org/10.1016/S0364-5916%2896%2900034-X) | `f9456a87a28ab5ed1b8556ef763c16de969279c8a5158932e5534aa637c62e80` | [viewer](https://orchid-project.org/phase-diagrams/#AL-GE/AlGe-96Sri.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/AlGe-96Sri.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/AlGe-96Sri.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| AlGe-06Isl.tdb | 697.99 | FCC_A1 (x(Ge) 0.02671) + LIQUID (x(Ge) 0.27273) + DIAMOND_A4 (x(Ge) 0.97865) |
| AlGe-79Ans-LB.tdb | 695.88 | FCC_A1 (x(Ge) 0.02628) + LIQUID (x(Ge) 0.28388) + DIAMOND_A4 (x(Ge) 0.99916) |
| AlGe-96Sri.tdb | 697.34 | FCC_A1 (x(Ge) 0.02558) + LIQUID (x(Ge) 0.27974) + DIAMOND_A4 (x(Ge) 0.9838) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/AL/AL-GE.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/AL/AL-GE.json) · [CALPHAD hull AlGe-79Ans-LB](https://data.orchid-project.org/hulls/calphad-sgte/AL/AL-GE--AlGe-79Ans-LB.json) · [CALPHAD hull AlGe-96Sri](https://data.orchid-project.org/hulls/calphad-sgte/AL/AL-GE--AlGe-96Sri.json)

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
