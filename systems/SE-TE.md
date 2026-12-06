# Se–Te system

> Se–Te system: 0 accepted literature values (none) and 3 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/SE-TE.html · Markdown: https://data.orchid-project.org/systems/SE-TE.md

0 accepted literature values from 0 paper(s); 3 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#SE-TE/SeTe-12Gie.json) · [phases (3)](https://data.orchid-project.org/phases/pages/SE-TE.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/SE-TE.html) · [Markdown](https://data.orchid-project.org/systems/SE-TE.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| SeTe-12Gie.tdb | W. Gierlotka, W.-H. Wu, Int. J. Mater. Res., 103, 698-701(2012). [doi:10.3139/146.110677](https://doi.org/10.3139/146.110677) | `5ab5c2c49c0744c26b37803f20cb83c587856f2fb0df017c784f5b5c13e4cb1f` | [viewer](https://orchid-project.org/phase-diagrams/#SE-TE/SeTe-12Gie.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/SeTe-12Gie.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/SeTe-12Gie.json) |
| SeTe-21Fik.tdb | O. Fikar, J. Vrestal, A. Kroupa, S.-W. Chen, Calphad, 74, 102309(2021). [doi:10.1016/j.calphad.2021.102309](https://doi.org/10.1016/j.calphad.2021.102309) | `5d5099e229e713058f24807fd9721204c8e0cf50b8ffd4f77b4d0c03ea626fd9` | [viewer](https://orchid-project.org/phase-diagrams/#SE-TE/SeTe-21Fik.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/SeTe-21Fik.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/SeTe-21Fik.json) |
| SeTe-88Gho-LB.tdb | G. Ghosh, H.L. Lukas, L. Delaey, Calphad, 12, 295-99(1988). [doi:10.1016/0364-5916(88)90010-7](https://doi.org/10.1016/0364-5916%2888%2990010-7) | `a880e2b8c9d014443a48971e21756d7f7a5365dbee9cd620b77c176e2d299799` | [viewer](https://orchid-project.org/phase-diagrams/#SE-TE/SeTe-88Gho-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/SeTe-88Gho-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/SeTe-88Gho-LB.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| SeTe-88Gho-LB.tdb | 721.82 | GAS (x(Te) 7.000e-5) + LIQUID (x(Te) 0.9936) + HEXAGONAL_A8 (x(Te) 0.99692) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/SE/SE-TE.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/SE/SE-TE.json) · [CALPHAD hull SeTe-12Gie](https://data.orchid-project.org/hulls/calphad-sgte/SE/SE-TE--SeTe-12Gie.json) · [CALPHAD hull SeTe-88Gho-LB](https://data.orchid-project.org/hulls/calphad-sgte/SE/SE-TE--SeTe-88Gho-LB.json)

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
