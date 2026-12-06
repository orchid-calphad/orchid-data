# Cu–U phases

> Cu–U system: 7 phases (tier A 5, liquid 1, needs_review 1); 6 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/CU-U.html · Markdown: https://data.orchid-project.org/phases/pages/CU-U.md

7 phases (tier A 5, liquid 1, needs_review 1); 6 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=CU-U) · [full JSON](https://data.orchid-project.org/phases/systems/CU-U.json) · [Cu–U system page](https://data.orchid-project.org/systems/CU-U.html) · [Markdown](https://data.orchid-project.org/phases/pages/CU-U.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Cu–U system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [ORTHORHOMBIC_A20](#phase-cu-u-a20-orthorhombic); _phase:cu-u:a20-orthorhombic_ | alpha-U · A20 · oC4 · Cmcm (63) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–942.02 K, x(U) 1–1 | 0 | 1 |
| [BCC_A2](#phase-cu-u-bcc-a2); _phase:cu-u:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1049.28–3999.24 K, x(U) 0.97899–1 | 0 | 1 |
| [CU5U_C15B](#phase-cu-u-cu5u-c15b); _phase:cu-u:cu5u-c15b_ | AuBe5 · C15_b · cF24 · F-43m (216) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1320.14 K, x(U) 0.16667–0.16667 | 0 | 1 |
| [FCC_A1](#phase-cu-u-fcc-a1); _phase:cu-u:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1358.77 K, x(U) 0–0 | 0 | 1 |
| [HCP_A3](#phase-cu-u-hcp-a3); _phase:cu-u:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-cu-u-liquid); _phase:cu-u:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1213.61–4000 K, x(U) 0–1 | 0 | 1 |
| [TETRAGONAL_U](#phase-cu-u-u-tetragonal); _phase:cu-u:u-tetragonal_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 930.66–1050.92 K, x(U) 0.99191–1 | 0 | 1 |

## ORTHORHOMBIC_A20 (Cu–U)

- Id: `phase:cu-u:a20-orthorhombic`; status `assigned`
- Structure: alpha-U · A20 · oC4 · Cmcm (63); type `st:a20-alpha-u-oc4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–942.02 K, x(U) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:a20-orthorhombic)

Names (2): _corpus: _corpus:phase:cu-u:a20-orthorhombic  
_tdb: _tdb:CuU-19Sol.tdb:ORTHORHOMBIC_A20  


### TDB models of ORTHORHOMBIC_A20 (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): ORTHORHOMBIC_A20, type code %, sha256 `59e1b140f2a16d26…`

~~~~text
44: PHASE ORTHORHOMBIC_A20 % 1 1 !
45: CONST ORTHORHOMBIC_A20 : CU U% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## BCC_A2 (Cu–U)

- Id: `phase:cu-u:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1049.28–3999.24 K, x(U) 0.97899–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:bcc-a2)

Names (2): _corpus: _corpus:phase:cu-u:bcc-a2  
_tdb: _tdb:CuU-19Sol.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): BCC_A2, type code %B, sha256 `59e1b140f2a16d26…`

~~~~text
34: PHASE BCC_A2 %B 2 1 3 !
35: CONST BCC_A2 : CU U% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## CU5U_C15B (Cu–U)

- Id: `phase:cu-u:cu5u-c15b`; status `assigned`
- Structure: AuBe5 · C15_b · cF24 · F-43m (216); type `st:c15-b-aube5-cf24`; tier A: standard phase name; confidence high
- Stoichiometry: Cu 0.8333, U 0.1667
- Stability: stable in 1 of 1 calculated diagram(s): 300–1320.14 K, x(U) 0.16667–0.16667
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:cu5u-c15b)

Names (2): _corpus: _corpus:phase:cu-u:cu5u-c15b  
_tdb: _tdb:CuU-19Sol.tdb:CU5U_C15B  


### TDB models of CU5U_C15B (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): CU5U_C15B, type code %, sha256 `59e1b140f2a16d26…`

~~~~text
54: PHASE CU5U_C15B % 2 5 1 !
55: CONST CU5U_C15B : CU : U : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## FCC_A1 (Cu–U)

- Id: `phase:cu-u:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1358.77 K, x(U) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:fcc-a1)

Names (2): _corpus: _corpus:phase:cu-u:fcc-a1  
_tdb: _tdb:CuU-19Sol.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): FCC_A1, type code %A, sha256 `59e1b140f2a16d26…`

~~~~text
29: PHASE FCC_A1 %A 2 1 1 !
30: CONST FCC_A1 : CU% U : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## HCP_A3 (Cu–U)

- Id: `phase:cu-u:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:hcp-a3)

Names (2): _corpus: _corpus:phase:cu-u:hcp-a3  
_tdb: _tdb:CuU-19Sol.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): HCP_A3, type code %A, sha256 `59e1b140f2a16d26…`

~~~~text
39: PHASE HCP_A3 %A 2 1 0.5 !
40: CONST HCP_A3 : CU U : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## LIQUID (Cu–U)

- Id: `phase:cu-u:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1213.61–4000 K, x(U) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:liquid)

Names (2): _corpus: _corpus:phase:cu-u:liquid  
_tdb: _tdb:CuU-19Sol.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): LIQUID, type code %, sha256 `59e1b140f2a16d26…`

~~~~text
24: PHASE LIQUID:L % 1 1 !
25: CONST LIQUID:L : CU U : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
_assessment that models this phase_

## TETRAGONAL_U (Cu–U)

- Id: `phase:cu-u:u-tetragonal`; status `needs_review`
- No structure assigned. Why: name_has_descriptive_tokens:TETRAGONAL; no_structure_token
- Candidate (sgte_mmc2): beta-U · A_b · tP30 · P4_2/mnm (136) — Hallstedt 2025 mmc2 row for TETRAGONAL_U: beta-U
- Candidate (tdb_comment): beta-U · tP30 · P4_2/mnm, SB: A_b — CuU-19Sol.tdb: 'Prototype beta-U (tP30, P4_2/mnm, SB: A_b)'
- Stability: stable in 1 of 1 calculated diagram(s): 930.66–1050.92 K, x(U) 0.99191–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cu-u:u-tetragonal)

Names (2): _corpus: _corpus:phase:cu-u:u-tetragonal  
_tdb: _tdb:CuU-19Sol.tdb:TETRAGONAL_U  


### TDB models of TETRAGONAL_U (1): PHASE and CONSTITUENT statements as written

[CuU-19Sol.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CuU-19Sol.tdb): TETRAGONAL_U, type code %, sha256 `59e1b140f2a16d26…`

~~~~text
49: PHASE TETRAGONAL_U % 1 1 !
50: CONST TETRAGONAL_U : CU U% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2019.05.294](https://doi.org/10.1016/j.jallcom.2019.05.294) L. Soldi, S. Gossé, A. Laplace, P. Bonnaillie, J. Schorne-Pinto, M. Roskosz, Experimental study and thermodynamic modelling of the Cu-Fe-Si-U sub-systems, Journal of Alloys and Compounds 799, 239-246 (2019).  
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
