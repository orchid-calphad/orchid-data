# Ag–Lu system

> Ag–Lu system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/AG-LU.html · Markdown: https://data.orchid-project.org/systems/AG-LU.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#AG-LU/AgLu-18Shi.json) · [phases (7)](https://data.orchid-project.org/phases/pages/AG-LU.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/AG-LU.html) · [Markdown](https://data.orchid-project.org/systems/AG-LU.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| AgLu-18Shi.tdb | C. Shi, Y. Du, B. Hu, B. Yang, Y. Pan, F. Guo, S. Liu, Q. Du, Calphad, 62, 207-14(2018). [doi:10.1016/j.calphad.2018.07.004](https://doi.org/10.1016/j.calphad.2018.07.004) | `be02bf2c5df06dfd9ee5a3d8c4021f73682dff99225723db426de58dcd693dd2` | [viewer](https://orchid-project.org/phase-diagrams/#AG-LU/AgLu-18Shi.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/AgLu-18Shi.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/AgLu-18Shi.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| AgLu-18Shi.tdb | 1328.91 | AG2LU_C11B (x(Lu) 0.33333) + LIQUID (x(Lu) 0.39739) + AGLU_B2 (x(Lu) 0.5) |
| AgLu-18Shi.tdb | 1328.91 | AG2LU_C11B (x(Lu) 0.33333) + LIQUID (x(Lu) 0.39737) + AGLU_B2 (x(Lu) 0.5) |
| AgLu-18Shi.tdb | 1328.91 | AG2LU_C11B (x(Lu) 0.33333) + LIQUID (x(Lu) 0.3976) + AGLU_B2 (x(Lu) 0.5) |
| AgLu-18Shi.tdb | 1190.21 | AG4LU_D1A (x(Lu) 0.2) + LIQUID (x(Lu) 0.21981) + AG2LU_C11B (x(Lu) 0.33333) |
| AgLu-18Shi.tdb | 1190.21 | AG4LU_D1A (x(Lu) 0.2) + LIQUID (x(Lu) 0.22003) + AG2LU_C11B (x(Lu) 0.33333) |
| AgLu-18Shi.tdb | 1161.99 | AGLU_B2 (x(Lu) 0.5) + LIQUID (x(Lu) 0.69317) + HCP_A3 (x(Lu) 0.99929) |
| AgLu-18Shi.tdb | 1161.99 | AGLU_B2 (x(Lu) 0.5) + LIQUID (x(Lu) 0.69317) + HCP_A3 (x(Lu) 0.99928) |
| AgLu-18Shi.tdb | 1088.01 | FCC_A1 (x(Lu) 0.06284) + LIQUID (x(Lu) 0.11603) + AG4LU_D1A (x(Lu) 0.2) |
| AgLu-18Shi.tdb | 1088.01 | FCC_A1 (x(Lu) 0.06284) + LIQUID (x(Lu) 0.11598) + AG4LU_D1A (x(Lu) 0.2) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/AG/AG-LU.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/AG/AG-LU.json)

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
