# Np–Pu system

> Np–Pu system: 0 accepted literature values (none) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/NP-PU.html · Markdown: https://data.orchid-project.org/systems/NP-PU.md

0 accepted literature values from 0 paper(s); 1 calculated phase diagram(s).

Data: [interactive phase diagram](https://orchid-project.org/phase-diagrams/#NP-PU/NpPu-10Kur.json) · [phases (11)](https://data.orchid-project.org/phases/pages/NP-PU.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/NP-PU.html) · [Markdown](https://data.orchid-project.org/systems/NP-PU.md)

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| NpPu-10Kur.tdb | M. Kurata, IOP Conf. Ser.: Mater. Sci. Eng., 9, 012023(2010). | `4debc868e0be8e017654f270698b5739e2b9001666e57d55c84754aabb10593d` | [viewer](https://orchid-project.org/phase-diagrams/#NP-PU/NpPu-10Kur.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/NpPu-10Kur.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/NpPu-10Kur.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| NpPu-10Kur.tdb | 820.42 | TETRAG_AD (x(Pu) 0.20743) + BETA_PU (x(Pu) 0.2149) + BCC_A2 (x(Pu) 0.2245) |
| NpPu-10Kur.tdb | 776.31 | BETA_PU (x(Pu) 0.50722) + NPPU_ETA (x(Pu) 0.52046) + BCC_A2 (x(Pu) 0.53904) |
| NpPu-10Kur.tdb | 709.96 | NPPU_ETA (x(Pu) 0.91658) + BCC_A2 (x(Pu) 0.92619) + TETRAGONAL_A6 (x(Pu) 0.94627) |
| NpPu-10Kur.tdb | 700.79 | NPPU_ETA (x(Pu) 0.92163) + TETRAGONAL_A6 (x(Pu) 0.94993) + FCC_A1 (x(Pu) 0.95063) |
| NpPu-10Kur.tdb | 599.83 | NPPU_ETA (x(Pu) 0.97329) + GAMMA_PU (x(Pu) 0.98334) + FCC_A1 (x(Pu) 0.98511) |
| NpPu-10Kur.tdb | 570.04 | TETRAG_AD (x(Pu) 0.19317) + BETA_PU (x(Pu) 0.20885) + ALPHA_PU (x(Pu) 0.22322) |
| NpPu-10Kur.tdb | 554.55 | BETA_PU (x(Pu) 0.97019) + NPPU_ETA (x(Pu) 0.97281) + GAMMA_PU (x(Pu) 0.98368) |
| NpPu-10Kur.tdb | 549.1 | ORTHO_AC (x(Pu) 0.05172) + TETRAG_AD (x(Pu) 0.06275) + ALPHA_PU (x(Pu) 0.08645) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/NP/NP-PU.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/NP/NP-PU.json)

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
