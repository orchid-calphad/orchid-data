# Ti–W phases

> Ti–W system: 4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/TI-W.html · Markdown: https://data.orchid-project.org/phases/pages/TI-W.md

4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=TI-W) · [full JSON](https://data.orchid-project.org/phases/systems/TI-W.json) · [Ti–W system page](https://data.orchid-project.org/systems/TI-W.html) · [Markdown](https://data.orchid-project.org/phases/pages/TI-W.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Ti–W system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-ti-w-bcc-a2); _phase:ti-w:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 4 of 4 calculated diagram(s): 300–3999.9 K, x(W) 0–1 | 8 | 4 |
| [FCC_A1](#phase-ti-w-fcc-a1); _phase:ti-w:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 4 calculated diagram(s) | 0 | 4 |
| [HCP_A3](#phase-ti-w-hcp-a3); _phase:ti-w:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 4 of 4 calculated diagram(s): 300–1323.74 K, x(W) 0–0.0023 | 8 | 4 |
| [LIQUID](#phase-ti-w-liquid); _phase:ti-w:liquid_ | liquid | liquid | stable in 4 of 4 calculated diagram(s): 1847.25–4000 K, x(W) 0–1 | 0 | 4 |

## BCC_A2 (Ti–W)

- Id: `phase:ti-w:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 4 of 4 calculated diagram(s): 300–3999.9 K, x(W) 0–1
- Literature: 8 values (8 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ti-w:bcc-a2)

Names (6): _corpus: _corpus:phase:ti-w:bcc-a2  
_paper: _paper:10.1179/mst.1993.9.5.378:bcc  
_tdb: _tdb:TiW-93Jin.tdb:BCC_A2, tdb:TiW-93Jon.tdb:BCC_A2, tdb:TiW-96Jon-LB.tdb:BCC_A2, tdb:TiW-98Sau.tdb:BCC_A2  


### TDB models of BCC_A2 (4): PHASE and CONSTITUENT statements as written

[TiW-93Jin.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jin.tdb): BCC_A2, type code %B, sha256 `95099e4555c37256…`

~~~~text
29: PHASE BCC_A2 %B 2 1 3 !
30: CONST BCC_A2 : TI W : VA : !
~~~~

[TiW-93Jon.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jon.tdb): BCC_A2, type code %B, sha256 `b6e1ce9b615db11c…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : TI W : VA : !
~~~~

[TiW-96Jon-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-96Jon-LB.tdb): BCC_A2, type code %B, sha256 `be3e187f7db10114…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : TI W : VA : !
~~~~

[TiW-98Sau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-98Sau.tdb): BCC_A2, type code %B, sha256 `36471f2901b23e3c…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : TI W : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1179/mst.1993.9.5.378](https://doi.org/10.1179/mst.1993.9.5.378) Zhan-peng Jin, Caian Qiu, Thermodynamic evaluation of Ti–W system, Materials Science and Technology 9, 378-383 (1993).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1515/ijmr-1996-871008](https://doi.org/10.1515/ijmr-1996-871008) S. Jonsson, Z. Metallkd., 87, 784-87(1996).  
_assessment that models this phase_

## FCC_A1 (Ti–W)

- Id: `phase:ti-w:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 4 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ti-w:fcc-a1)

Names (5): _corpus: _corpus:phase:ti-w:fcc-a1  
_tdb: _tdb:TiW-93Jin.tdb:FCC_A1, tdb:TiW-93Jon.tdb:FCC_A1, tdb:TiW-96Jon-LB.tdb:FCC_A1, tdb:TiW-98Sau.tdb:FCC_A1  


### TDB models of FCC_A1 (4): PHASE and CONSTITUENT statements as written

[TiW-93Jin.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jin.tdb): FCC_A1, type code %A, sha256 `95099e4555c37256…`

~~~~text
24: PHASE FCC_A1 %A 2 1 1 !
25: CONST FCC_A1 : TI W : VA : !
~~~~

[TiW-93Jon.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jon.tdb): FCC_A1, type code %A, sha256 `b6e1ce9b615db11c…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : TI W : VA : !
~~~~

[TiW-96Jon-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-96Jon-LB.tdb): FCC_A1, type code %A, sha256 `be3e187f7db10114…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : TI W : VA : !
~~~~

[TiW-98Sau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-98Sau.tdb): FCC_A1, type code %A, sha256 `36471f2901b23e3c…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : TI W : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1179/mst.1993.9.5.378](https://doi.org/10.1179/mst.1993.9.5.378) Zhan-peng Jin, Caian Qiu, Thermodynamic evaluation of Ti–W system, Materials Science and Technology 9, 378-383 (1993).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1996-871008](https://doi.org/10.1515/ijmr-1996-871008) S. Jonsson, Z. Metallkd., 87, 784-87(1996).  
_assessment that models this phase_

## HCP_A3 (Ti–W)

- Id: `phase:ti-w:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 4 of 4 calculated diagram(s): 300–1323.74 K, x(W) 0–0.0023
- Literature: 8 values (8 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ti-w:hcp-a3)

Names (6): _corpus: _corpus:phase:ti-w:hcp-a3  
_paper: _paper:10.1179/mst.1993.9.5.378:hcp  
_tdb: _tdb:TiW-93Jin.tdb:HCP_A3, tdb:TiW-93Jon.tdb:HCP_A3, tdb:TiW-96Jon-LB.tdb:HCP_A3, tdb:TiW-98Sau.tdb:HCP_A3  


### TDB models of HCP_A3 (4): PHASE and CONSTITUENT statements as written

[TiW-93Jin.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jin.tdb): HCP_A3, type code %A, sha256 `95099e4555c37256…`

~~~~text
34: PHASE HCP_A3 %A 2 1 0.5 !
35: CONST HCP_A3 : TI% W : VA : !
~~~~

[TiW-93Jon.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jon.tdb): HCP_A3, type code %A, sha256 `b6e1ce9b615db11c…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : TI% W : VA : !
~~~~

[TiW-96Jon-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-96Jon-LB.tdb): HCP_A3, type code %A, sha256 `be3e187f7db10114…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : TI% W : VA : !
~~~~

[TiW-98Sau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-98Sau.tdb): HCP_A3, type code %A, sha256 `36471f2901b23e3c…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : TI% W : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1179/mst.1993.9.5.378](https://doi.org/10.1179/mst.1993.9.5.378) Zhan-peng Jin, Caian Qiu, Thermodynamic evaluation of Ti–W system, Materials Science and Technology 9, 378-383 (1993).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1515/ijmr-1996-871008](https://doi.org/10.1515/ijmr-1996-871008) S. Jonsson, Z. Metallkd., 87, 784-87(1996).  
_assessment that models this phase_

## LIQUID (Ti–W)

- Id: `phase:ti-w:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 4 of 4 calculated diagram(s): 1847.25–4000 K, x(W) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ti-w:liquid)

Names (5): _corpus: _corpus:phase:ti-w:liquid  
_tdb: _tdb:TiW-93Jin.tdb:LIQUID, tdb:TiW-93Jon.tdb:LIQUID, tdb:TiW-96Jon-LB.tdb:LIQUID, tdb:TiW-98Sau.tdb:LIQUID  


### TDB models of LIQUID (4): PHASE and CONSTITUENT statements as written

[TiW-93Jin.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jin.tdb): LIQUID, type code %, sha256 `95099e4555c37256…`

~~~~text
19: PHASE LIQUID:L % 1 1 !
20: CONST LIQUID:L : TI W : !
~~~~

[TiW-93Jon.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-93Jon.tdb): LIQUID, type code %, sha256 `b6e1ce9b615db11c…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : TI W : !
~~~~

[TiW-96Jon-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-96Jon-LB.tdb): LIQUID, type code %, sha256 `be3e187f7db10114…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : TI W : !
~~~~

[TiW-98Sau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/TiW-98Sau.tdb): LIQUID, type code %, sha256 `36471f2901b23e3c…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : TI W : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1179/mst.1993.9.5.378](https://doi.org/10.1179/mst.1993.9.5.378) Zhan-peng Jin, Caian Qiu, Thermodynamic evaluation of Ti–W system, Materials Science and Technology 9, 378-383 (1993).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1996-871008](https://doi.org/10.1515/ijmr-1996-871008) S. Jonsson, Z. Metallkd., 87, 784-87(1996).  
_assessment that models this phase_

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Registry: phase registry of binary systems (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-registry
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0); the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work).

Version 1, machine-extracted: values were read by language-model readers constrained to quote their source and checked automatically, and the release was then audited on the printed pages by adversarial audits, an independent second review of fit-facing records and a preliminary human review of a frozen sample. Flags such as accepted and ESPEI-ready record screening results, not certification; known issues are listed in the release notes.

```bibtex
@misc{orchid_phase_registry_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Registry: phase registry of binary systems}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-phase-registry},
  url       = {https://doi.org/10.5281/zenodo.PENDING-phase-registry},
  note      = {Version 1, machine-extracted}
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

Derived data CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)): cite the ORCHID phase registry and the sources named on the page (TDB assessments, Hallstedt 2025, Materials Project, OQMD). TDB statements are quoted as written; parameter expressions are not reproduced. Field reference: [SCHEMA.md](https://data.orchid-project.org/phases/SCHEMA.md). Machine-readable guide: [llms.txt](https://data.orchid-project.org/llms.txt).
