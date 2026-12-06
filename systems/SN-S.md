# Sn–S system

> Sn–S system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/SN-S.html · Markdown: https://data.orchid-project.org/systems/SN-S.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#SN-S/SnS-16Lin.json) · [Markdown](https://data.orchid-project.org/systems/SN-S.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| SnS-16Lin.tdb | G. Lindwall, S. Shang, N.R. Kelly, T. Anderson, Z.-K. Liu, Solar Energy, 125, 314-23(2016). [doi:10.1016/j.solener.2015.12.013](https://doi.org/10.1016/j.solener.2015.12.013) | `a98aa54f782a94e2fe112e6c04f2a45e08c47a67724fee73f57c26c79a59e7d0` | [viewer](https://orchid-project.org/phase-diagrams/#SN-S/SnS-16Lin.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/SnS-16Lin.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/SnS-16Lin.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| SnS-16Lin.tdb | 1552.72 | LIQUID (x(S) 0.08632) + LIQUID#2 (x(S) 0.4675) + GAS (x(S) 0.50039) |
| SnS-16Lin.tdb | 1137.27 | LIQUID#2 (x(S) 0.07117) + LIQUID (x(S) 0.46501) + SNS_B33 (x(S) 0.5) |
| SnS-16Lin.tdb | 1083.33 | LIQUID (x(S) 0.60743) + SNS2_C6 (x(S) 0.66667) + GAS (x(S) 0.99954) |
| SnS-16Lin.tdb | 1030.72 | LIQUID (x(S) 0.59057) + SN2S3 (x(S) 0.6) + SNS2_C6 (x(S) 0.66667) |
| SnS-16Lin.tdb | 966.87 | SNS_B33 (x(S) 0.5) + LIQUID (x(S) 0.55671) + SN2S3 (x(S) 0.6) |
| SnS-16Lin.tdb | 875.02 | SNS_B16 (x(S) 0.5) + SNS_B33 (x(S) 0.5) + SN2S3 (x(S) 0.6) |
| SnS-16Lin.tdb | 875.02 | LIQUID (x(S) 0.01466) + SNS_B16 (x(S) 0.5) + SNS_B33 (x(S) 0.5) |
| SnS-16Lin.tdb | 735.38 | SNS2_C6 (x(S) 0.66667) + LIQUID (x(S) 0.99981) + GAS (x(S) 1) |
| SnS-16Lin.tdb | 505 | BCT_A5 (x(S) 0) + LIQUID (x(S) 2.500e-4) + SNS_B16 (x(S) 0.5) |
| SnS-16Lin.tdb | 388.36 | SNS2_C6 (x(S) 0.66667) + MONOCLINIC_S (x(S) 1) + LIQUID (x(S) 1) |
| SnS-16Lin.tdb | 368.3 | SNS2_C6 (x(S) 0.66667) + MONOCLINIC_S (x(S) 1) + ORTHORHOMBIC_A16 (x(S) 1) |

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
