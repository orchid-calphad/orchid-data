# Ta–N system

> Ta–N system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/TA-N.html · Markdown: https://data.orchid-project.org/systems/TA-N.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#TA-N/TaN-98Fri-LB.json) · [Markdown](https://data.orchid-project.org/systems/TA-N.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| TaN-98Fri-LB.tdb | K. Frisk, J. Alloys Compd., 278, 216-26(1998). [doi:10.1016/S0925-8388(98)00582-9](https://doi.org/10.1016/S0925-8388%2898%2900582-9) | `1ccb77038a7bdc04590dea15b2c6212d86a0085834187b559be85bf738937b9c` | [viewer](https://orchid-project.org/phase-diagrams/#TA-N/TaN-98Fri-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/TaN-98Fri-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/TaN-98Fri-LB.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| TaN-98Fri-LB.tdb | 2993.7 | LIQUID (x(N) 0.23838) + HCP_A3 (x(N) 0.29575) + N2GAS (x(N) 1) |
| TaN-98Fri-LB.tdb | 2993.7 | LIQUID (x(N) 0.2384) + HCP_A3 (x(N) 0.29576) + N2GAS (x(N) 1) |
| TaN-98Fri-LB.tdb | 2591.13 | BCC_A2 (x(N) 0.10704) + LIQUID (x(N) 0.16173) + HCP_A3 (x(N) 0.2347) |
| TaN-98Fri-LB.tdb | 2281.07 | HCP_A3 (x(N) 0.33037) + FCC_A1 (x(N) 0.41782) + N2GAS (x(N) 1) |
| TaN-98Fri-LB.tdb | 2079.56 | FCC_A1 (x(N) 0.44066) + TAN_EPS (x(N) 0.5) + N2GAS (x(N) 1) |
| TaN-98Fri-LB.tdb | 1966.92 | HCP_A3 (x(N) 0.33194) + FCC_A1 (x(N) 0.424) + TAN_EPS (x(N) 0.5) |

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Diagrams: calculated binary phase diagrams (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-diagrams
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work); A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0).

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
