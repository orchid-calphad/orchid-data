# Ca–Sr phases

> Ca–Sr system: 4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/CA-SR.html · Markdown: https://data.orchid-project.org/phases/pages/CA-SR.md

4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=CA-SR) · [full JSON](https://data.orchid-project.org/phases/systems/CA-SR.json) · [Ca–Sr system page](https://data.orchid-project.org/systems/CA-SR.html) · [Markdown](https://data.orchid-project.org/phases/pages/CA-SR.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Ca–Sr system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-ca-sr-bcc-a2); _phase:ca-sr:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 716.03–1175 K, x(Sr) 0–1 | 0 | 2 |
| [FCC_A1](#phase-ca-sr-fcc-a1); _phase:ca-sr:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 299.78–820 K, x(Sr) 0–1 | 0 | 2 |
| [HCP_A3](#phase-ca-sr-hcp-a3); _phase:ca-sr:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [LIQUID](#phase-ca-sr-liquid); _phase:ca-sr:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 1012.17–2500 K, x(Sr) 0–1 | 0 | 2 |

## BCC_A2 (Ca–Sr)

- Id: `phase:ca-sr:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 716.03–1175 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ca-sr:bcc-a2)

Names (3): _corpus: _corpus:phase:ca-sr:bcc-a2  
_tdb: _tdb:CaSr-03Zho.tdb:BCC_A2, tdb:CaSr-07Shi.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[CaSr-03Zho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-03Zho.tdb): BCC_A2, type code %B, sha256 `b8538512e55eacb5…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : CA% SR% : VA : !
~~~~

[CaSr-07Shi.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-07Shi.tdb): BCC_A2, type code %B, sha256 `11fdb0087a5341fa…`

~~~~text
32: PHASE BCC_A2 %B 2 1 3 !
33: CONST BCC_A2 : CA% SR% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497103770330325](https://doi.org/10.1361/105497103770330325) Yu Zhong, Koray Ozturk, Zi-Kui Liu, Thermodynamic modeling of the Ca-Sr-Zn ternary system, JPE 24, 340-346 (2003).  
_assessment that models this phase_

## FCC_A1 (Ca–Sr)

- Id: `phase:ca-sr:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 299.78–820 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ca-sr:fcc-a1)

Names (3): _corpus: _corpus:phase:ca-sr:fcc-a1  
_tdb: _tdb:CaSr-03Zho.tdb:FCC_A1, tdb:CaSr-07Shi.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[CaSr-03Zho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-03Zho.tdb): FCC_A1, type code %A, sha256 `b8538512e55eacb5…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : CA% SR% : VA : !
~~~~

[CaSr-07Shi.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-07Shi.tdb): FCC_A1, type code %A, sha256 `11fdb0087a5341fa…`

~~~~text
27: PHASE FCC_A1 %A 2 1 1 !
28: CONST FCC_A1 : CA% SR% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497103770330325](https://doi.org/10.1361/105497103770330325) Yu Zhong, Koray Ozturk, Zi-Kui Liu, Thermodynamic modeling of the Ca-Sr-Zn ternary system, JPE 24, 340-346 (2003).  
_assessment that models this phase_

## HCP_A3 (Ca–Sr)

- Id: `phase:ca-sr:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ca-sr:hcp-a3)

Names (3): _corpus: _corpus:phase:ca-sr:hcp-a3  
_tdb: _tdb:CaSr-03Zho.tdb:HCP_A3, tdb:CaSr-07Shi.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[CaSr-03Zho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-03Zho.tdb): HCP_A3, type code %A, sha256 `b8538512e55eacb5…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : CA SR : VA : !
~~~~

[CaSr-07Shi.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-07Shi.tdb): HCP_A3, type code %A, sha256 `11fdb0087a5341fa…`

~~~~text
37: PHASE HCP_A3 %A 2 1 0.5 !
38: CONST HCP_A3 : CA SR : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497103770330325](https://doi.org/10.1361/105497103770330325) Yu Zhong, Koray Ozturk, Zi-Kui Liu, Thermodynamic modeling of the Ca-Sr-Zn ternary system, JPE 24, 340-346 (2003).  
_assessment that models this phase_

## LIQUID (Ca–Sr)

- Id: `phase:ca-sr:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 1012.17–2500 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ca-sr:liquid)

Names (3): _corpus: _corpus:phase:ca-sr:liquid  
_tdb: _tdb:CaSr-03Zho.tdb:LIQUID, tdb:CaSr-07Shi.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[CaSr-03Zho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-03Zho.tdb): LIQUID, type code %, sha256 `b8538512e55eacb5…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : CA SR : !
~~~~

[CaSr-07Shi.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CaSr-07Shi.tdb): LIQUID, type code %, sha256 `11fdb0087a5341fa…`

~~~~text
22: PHASE LIQUID:L % 1 1 !
23: CONST LIQUID:L : CA SR : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497103770330325](https://doi.org/10.1361/105497103770330325) Yu Zhong, Koray Ozturk, Zi-Kui Liu, Thermodynamic modeling of the Ca-Sr-Zn ternary system, JPE 24, 340-346 (2003).  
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
