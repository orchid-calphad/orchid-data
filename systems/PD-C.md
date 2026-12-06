# Pd–C system

> Pd–C system: 0 accepted literature values (none) and 3 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/PD-C.html · Markdown: https://data.orchid-project.org/systems/PD-C.md

0 accepted literature values from 0 paper(s); 3 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#PD-C/PdC-04Kor-LB.json) · [Markdown](https://data.orchid-project.org/systems/PD-C.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| PdC-04Kor-LB.tdb | J. Korb, unpublished work, GTT, 2004. | `f28cef69e245166a2189f95730e0d6d6f71529750ab10e32040a8ccb3b8e81e2` | [viewer](https://orchid-project.org/phase-diagrams/#PD-C/PdC-04Kor-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/PdC-04Kor-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/PdC-04Kor-LB.json) |
| PdC-06Du.tdb | Z. Du, C. Guo, X. Yang, T. Liu, Intermetallics, 14, 560-69(2006). [doi:10.1016/j.intermet.2005.09.008](https://doi.org/10.1016/j.intermet.2005.09.008) | `53286c430748055047c94b061c15305a137384ecd3d28b78287a94b295a8d071` | [viewer](https://orchid-project.org/phase-diagrams/#PD-C/PdC-06Du.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/PdC-06Du.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/PdC-06Du.json) |
| PdC-20Jia.tdb | C. Jiang, I.J. van Rooyen, S. Meher, Comput. Mater. Sci., 171, 109238(2020). [doi:10.1016/j.commatsci.2019.109238](https://doi.org/10.1016/j.commatsci.2019.109238) | `321588b3daac71cd2a60b2c4a82a775b89152352bcafa722b48627ea266024b3` | [viewer](https://orchid-project.org/phase-diagrams/#PD-C/PdC-20Jia.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/PdC-20Jia.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/PdC-20Jia.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| PdC-04Kor-LB.tdb | 1765.16 | FCC_A1 (x(C) 0.08565) + LIQUID (x(C) 0.16312) + GRAPHITE_A9 (x(C) 1) |
| PdC-06Du.tdb | 1776.71 | FCC_A1 (x(C) 0.07855) + LIQUID (x(C) 0.19724) + GRAPHITE_A9 (x(C) 1) |
| PdC-06Du.tdb | 1776.7 | FCC_A1 (x(C) 0.07849) + LIQUID (x(C) 0.19628) + GRAPHITE_A9 (x(C) 1) |
| PdC-20Jia.tdb | 1777.01 | FCC_A1 (x(C) 0.04979) + LIQUID (x(C) 0.07828) + GRAPHITE_A9 (x(C) 1) |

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
