# Dy–Mn phases

> Dy–Mn system: 9 phases (tier A 8, liquid 1); 9 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/DY-MN.html · Markdown: https://data.orchid-project.org/phases/pages/DY-MN.md

9 phases (tier A 8, liquid 1); 9 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=DY-MN) · [full JSON](https://data.orchid-project.org/phases/systems/DY-MN.json) · [Dy–Mn system page](https://data.orchid-project.org/systems/DY-MN.html) · [Markdown](https://data.orchid-project.org/phases/pages/DY-MN.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Dy–Mn system (9)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-dy-mn-bcc-a2); _phase:dy-mn:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 1390–2499.94 K, x(Mn) 0–1 | 2 | 2 |
| [CBCC_A12](#phase-dy-mn-cbcc-a12); _phase:dy-mn:cbcc-a12_ | alpha-Mn · A12 · cI58 · I-43m (217) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–984.84 K, x(Mn) 0.99827–1 | 1 | 2 |
| [CUB_A13](#phase-dy-mn-cub-a13); _phase:dy-mn:cub-a13_ | beta-Mn · A13 · cP20 · P4_132 (213) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 301.09–1404.99 K, x(Mn) 0.99392–1 | 3 | 2 |
| [DY6MN23_D8A](#phase-dy-mn-dy6mn23-d8a); _phase:dy-mn:dy6mn23-d8a_ | Mn23Th6 · D8_a · cF116 · Fm-3m (225) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–1377.19 K, x(Mn) 0.7931–0.7931 | 4 | 2 |
| [DYMN12_D2B](#phase-dy-mn-dymn12-d2b); _phase:dy-mn:dymn12-d2b_ | Mn12Th · D2_b · tI26 · I4/mmm (139) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–1350.96 K, x(Mn) 0.92308–0.92308 | 7 | 2 |
| [DYMN2_C15](#phase-dy-mn-dymn2-c15); _phase:dy-mn:dymn2-c15_ | Cu2Mg · C15 · cF24 · Fd-3m (227) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–1386.09 K, x(Mn) 0.66667–0.66667 | 4 | 2 |
| [FCC_A1](#phase-dy-mn-fcc-a1); _phase:dy-mn:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 1348.14–1516 K, x(Mn) 0.99197–1 | 6 | 2 |
| [HCP_A3](#phase-dy-mn-hcp-a3); _phase:dy-mn:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–1659 K, x(Mn) 0–0.00157 | 2 | 2 |
| [LIQUID](#phase-dy-mn-liquid); _phase:dy-mn:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 1126.9–2500 K, x(Mn) 0–1 | 10 | 2 |

## BCC_A2 (Dy–Mn)

- Id: `phase:dy-mn:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 1390–2499.94 K, x(Mn) 0–1
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:bcc-a2)

Names (4): _corpus: _corpus:phase:dy-mn:bcc-a2  
_paper: _paper:10.1016/j.jallcom.2008.01.092:δMn  
_tdb: _tdb:DyMn-09Wan.tdb:BCC_A2, tdb:DyMn-19Wan.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): BCC_A2, type code %B, sha256 `3b24eadf5c97090e…`

~~~~text
35: PHASE BCC_A2 %B 2 1 3 !
36: CONST BCC_A2 : DY% MN% : VA : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): BCC_A2, type code %B, sha256 `941437262c6a2fdc…`

~~~~text
32: PHASE BCC_A2 %B 2 1 3 !
33: CONST BCC_A2 : DY% MN% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_

## CBCC_A12 (Dy–Mn)

- Id: `phase:dy-mn:cbcc-a12`; status `assigned`
- Structure: alpha-Mn · A12 · cI58 · I-43m (217); type `st:a12-alpha-mn-ci58`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–984.84 K, x(Mn) 0.99827–1
- Literature: 1 values (1 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:cbcc-a12)

Names (4): _corpus: _corpus:phase:dy-mn:cbcc-a12  
_paper: _paper:10.1016/j.jallcom.2008.01.092:αMn  
_tdb: _tdb:DyMn-09Wan.tdb:CBCC_A12, tdb:DyMn-19Wan.tdb:CBCC_A12  


### TDB models of CBCC_A12 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): CBCC_A12, type code %A, sha256 `3b24eadf5c97090e…`

~~~~text
45: PHASE CBCC_A12 %A 2 1 1 !
46: CONST CBCC_A12 : DY MN : VA : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): CBCC_A12, type code %A, sha256 `941437262c6a2fdc…`

~~~~text
42: PHASE CBCC_A12 %A 2 1 1 !
43: CONST CBCC_A12 : MN : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_

## CUB_A13 (Dy–Mn)

- Id: `phase:dy-mn:cub-a13`; status `assigned`
- Structure: beta-Mn · A13 · cP20 · P4_132 (213); type `st:a13-beta-mn-cp20`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 301.09–1404.99 K, x(Mn) 0.99392–1
- Literature: 3 values (3 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:cub-a13)

Names (4): _corpus: _corpus:phase:dy-mn:cub-a13  
_paper: _paper:10.1016/j.jallcom.2008.01.092:βMn  
_tdb: _tdb:DyMn-09Wan.tdb:CUB_A13, tdb:DyMn-19Wan.tdb:CUB_A13  


### TDB models of CUB_A13 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): CUB_A13, type code %, sha256 `3b24eadf5c97090e…`

~~~~text
50: PHASE CUB_A13 % 2 1 1 !
51: CONST CUB_A13 : DY MN : VA : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): CUB_A13, type code %, sha256 `941437262c6a2fdc…`

~~~~text
47: PHASE CUB_A13 % 2 1 1 !
48: CONST CUB_A13 : MN : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_

## DY6MN23_D8A (Dy–Mn)

- Id: `phase:dy-mn:dy6mn23-d8a`; status `assigned`
- Structure: Mn23Th6 · D8_a · cF116 · Fm-3m (225); type `st:d8-a-mn23th6-cf116`; tier A: standard phase name; confidence high
- Stoichiometry: Dy 0.2069, Mn 0.7931
- Stability: stable in 2 of 2 calculated diagram(s): 300–1377.19 K, x(Mn) 0.7931–0.7931
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:dy6mn23-d8a)

Names (4): _corpus: _corpus:phase:dy-mn:dy6mn23-d8a  
_paper: _paper:10.1016/j.jallcom.2008.01.092:Dy6Mn23  
_tdb: _tdb:DyMn-09Wan.tdb:DY6MN23_D8A, tdb:DyMn-19Wan.tdb:DY6MN23_D8A  


### TDB models of DY6MN23_D8A (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): DY6MN23_D8A, type code %A, sha256 `3b24eadf5c97090e…`

~~~~text
60: PHASE DY6MN23_D8A %A 2 6 23 !
61: CONST DY6MN23_D8A : DY : MN : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): DY6MN23_D8A, type code %A, sha256 `941437262c6a2fdc…`

~~~~text
57: PHASE DY6MN23_D8A %A 2 6 23 !
58: CONST DY6MN23_D8A : DY : MN : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1967-580307](https://doi.org/10.1515/ijmr-1967-580307) H.R. Kirchmayr, W. Lugscheider, Z. Metallkd. 58 (1967) 185– 188.  
_cited as the source of values for this phase_

## DYMN12_D2B (Dy–Mn)

- Id: `phase:dy-mn:dymn12-d2b`; status `assigned`
- Structure: Mn12Th · D2_b · tI26 · I4/mmm (139); type `st:d2-b-mn12th-ti26`; tier A: standard phase name; confidence high
- Stoichiometry: Dy 0.0769, Mn 0.9231
- Stability: stable in 2 of 2 calculated diagram(s): 300–1350.96 K, x(Mn) 0.92308–0.92308
- Literature: 7 values (7 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:dymn12-d2b)

Names (4): _corpus: _corpus:phase:dy-mn:dymn12-d2b  
_paper: _paper:10.1016/j.jallcom.2008.01.092:DyMn12  
_tdb: _tdb:DyMn-09Wan.tdb:DYMN12_D2B, tdb:DyMn-19Wan.tdb:DYMN12_D2B  


### TDB models of DYMN12_D2B (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): DYMN12_D2B, type code %A, sha256 `3b24eadf5c97090e…`

~~~~text
65: PHASE DYMN12_D2B %A 2 1 12 !
66: CONST DYMN12_D2B : DY : MN : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): DYMN12_D2B, type code %, sha256 `941437262c6a2fdc…`

~~~~text
62: PHASE DYMN12_D2B % 2 1 12 !
63: CONST DYMN12_D2B : DY : MN : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1967-580307](https://doi.org/10.1515/ijmr-1967-580307) H.R. Kirchmayr, W. Lugscheider, Z. Metallkd. 58 (1967) 185– 188.  
_cited as the source of values for this phase_

## DYMN2_C15 (Dy–Mn)

- Id: `phase:dy-mn:dymn2-c15`; status `assigned`
- Structure: Cu2Mg · C15 · cF24 · Fd-3m (227); type `st:c15-cu2mg-cf24`; tier A: standard phase name; confidence high
- Stoichiometry: Dy 0.3333, Mn 0.6667
- Stability: stable in 2 of 2 calculated diagram(s): 300–1386.09 K, x(Mn) 0.66667–0.66667
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:dymn2-c15)

Names (4): _corpus: _corpus:phase:dy-mn:dymn2-c15  
_paper: _paper:10.1016/j.jallcom.2008.01.092:DyMn2  
_tdb: _tdb:DyMn-09Wan.tdb:DYMN2_C15, tdb:DyMn-19Wan.tdb:DYMN2_C15  


### TDB models of DYMN2_C15 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): DYMN2_C15, type code %, sha256 `3b24eadf5c97090e…`

~~~~text
55: PHASE DYMN2_C15 % 2 1 2 !
56: CONST DYMN2_C15 : DY : MN : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): DYMN2_C15, type code %, sha256 `941437262c6a2fdc…`

~~~~text
52: PHASE DYMN2_C15 % 2 1 2 !
53: CONST DYMN2_C15 : DY : MN : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_

## FCC_A1 (Dy–Mn)

- Id: `phase:dy-mn:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 1348.14–1516 K, x(Mn) 0.99197–1
- Literature: 6 values (6 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:fcc-a1)

Names (4): _corpus: _corpus:phase:dy-mn:fcc-a1  
_paper: _paper:10.1016/j.jallcom.2008.01.092:γMn  
_tdb: _tdb:DyMn-09Wan.tdb:FCC_A1, tdb:DyMn-19Wan.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): FCC_A1, type code %A, sha256 `3b24eadf5c97090e…`

~~~~text
30: PHASE FCC_A1 %A 2 1 1 !
31: CONST FCC_A1 : DY MN% : VA : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): FCC_A1, type code %A, sha256 `941437262c6a2fdc…`

~~~~text
27: PHASE FCC_A1 %A 2 1 1 !
28: CONST FCC_A1 : DY MN% : VA : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1967-580307](https://doi.org/10.1515/ijmr-1967-580307) H.R. Kirchmayr, W. Lugscheider, Z. Metallkd. 58 (1967) 185– 188.  
_cited as the source of values for this phase_

## HCP_A3 (Dy–Mn)

- Id: `phase:dy-mn:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–1659 K, x(Mn) 0–0.00157
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:hcp-a3)

Names (4): _corpus: _corpus:phase:dy-mn:hcp-a3  
_paper: _paper:10.1016/j.jallcom.2008.01.092:αDy  
_tdb: _tdb:DyMn-09Wan.tdb:HCP_A3, tdb:DyMn-19Wan.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): HCP_A3, type code %A, sha256 `3b24eadf5c97090e…`

~~~~text
40: PHASE HCP_A3 %A 2 1 0.5 !
41: CONST HCP_A3 : DY% MN : VA : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): HCP_A3, type code %A, sha256 `941437262c6a2fdc…`

~~~~text
37: PHASE HCP_A3 %A 2 1 0.5 !
38: CONST HCP_A3 : DY% MN : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_

## LIQUID (Dy–Mn)

- Id: `phase:dy-mn:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 1126.9–2500 K, x(Mn) 0–1
- Literature: 10 values (10 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-mn:liquid)

Names (4): _corpus: _corpus:phase:dy-mn:liquid  
_paper: _paper:10.1016/j.jallcom.2008.01.092:L  
_tdb: _tdb:DyMn-09Wan.tdb:LIQUID, tdb:DyMn-19Wan.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[DyMn-09Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-09Wan.tdb): LIQUID, type code %, sha256 `3b24eadf5c97090e…`

~~~~text
25: PHASE LIQUID:L % 1 1 !
26: CONST LIQUID:L : DY MN : !
~~~~

[DyMn-19Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyMn-19Wan.tdb): LIQUID, type code %, sha256 `941437262c6a2fdc…`

~~~~text
22: PHASE LIQUID:L % 1 1 !
23: CONST LIQUID:L : DY MN : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/j.jallcom.2008.01.092](https://doi.org/10.1016/j.jallcom.2008.01.092) C.P. Wang, Z. Lin, X.J. Liu, Thermodynamic assessments of the Dy–Mn and Mn–Pr systems, Journal of Alloys and Compounds 469, 123-128 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/j.calphad.2019.101635](https://doi.org/10.1016/j.calphad.2019.101635) J. Wang, M. Qian, K.C. Yang, B. Wen, Z. Lu, M.H. Rong, G.H. Rao, H.Y. Zhou, Calphad, 66, 101635(2019).  
_assessment that models this phase_
- [doi:10.1515/ijmr-1967-580307](https://doi.org/10.1515/ijmr-1967-580307) H.R. Kirchmayr, W. Lugscheider, Z. Metallkd. 58 (1967) 185– 188.  
_cited as the source of values for this phase_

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
