# Rh–Ti system

> Rh–Ti system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/RH-TI.html · Markdown: https://data.orchid-project.org/systems/RH-TI.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#RH-TI/RhTi-22Hu.json) · [phases (8)](https://data.orchid-project.org/phases/pages/RH-TI.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/RH-TI.html) · [Markdown](https://data.orchid-project.org/systems/RH-TI.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| RhTi-22Hu.tdb | X. Hu, L. Chen, C. Zhan, K. Xu, M. Lou, K. Chang, Calphad, 76, 102386(2022). [doi:10.1016/j.calphad.2021.102386](https://doi.org/10.1016/j.calphad.2021.102386) | `9a0f1ecc0389a4aafc2453fcb5845de3a321b001a3a3f8cb043775a106032267` | [viewer](https://orchid-project.org/phase-diagrams/#RH-TI/RhTi-22Hu.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/RhTi-22Hu.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/RhTi-22Hu.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| RhTi-22Hu.tdb | 2115.61 | LIQUID (x(Ti) 0.34576) + B2_BCC (x(Ti) 0.37495) + RH5TI3 (x(Ti) 0.375) |
| RhTi-22Hu.tdb | 2040.04 | L12_FCC (x(Ti) 0.28094) + LIQUID (x(Ti) 0.30756) + RH5TI3 (x(Ti) 0.375) |
| RhTi-22Hu.tdb | 2040.03 | L12_FCC (x(Ti) 0.28084) + LIQUID (x(Ti) 0.3074) + RH5TI3 (x(Ti) 0.375) |
| RhTi-22Hu.tdb | 2001.2 | L12_FCC#2 (x(Ti) 0.17807) + LIQUID (x(Ti) 0.20075) + L12_FCC (x(Ti) 0.24544) |
| RhTi-22Hu.tdb | 1154.99 | HCP_A3 (x(Ti) 1) + B2_BCC (x(Ti) 1) + BCC_A2 (x(Ti) 1) |
| RhTi-22Hu.tdb | 535.24 | RHTI2 (x(Ti) 0.66667) + B2_BCC (x(Ti) 0.86636) + HCP_A3 (x(Ti) 0.99758) |
| RhTi-22Hu.tdb | 535.24 | RHTI2 (x(Ti) 0.66667) + BCC_A2 (x(Ti) 0.86639) + HCP_A3 (x(Ti) 0.99759) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/RH/RH-TI.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/RH/RH-TI.json)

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
