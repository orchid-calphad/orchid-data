# Cl–Mg phases

> Cl–Mg system: 7 phases (tier A 4, liquid 2, gas 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/CL-MG.html · Markdown: https://data.orchid-project.org/phases/pages/CL-MG.md

7 phases (tier A 4, liquid 2, gas 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=CL-MG) · [full JSON](https://data.orchid-project.org/phases/systems/CL-MG.json) · [Markdown](https://data.orchid-project.org/phases/pages/CL-MG.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Cl–Mg system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-cl-mg-bcc-a2); _phase:cl-mg:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-cl-mg-fcc-a1); _phase:cl-mg:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [GAS](#phase-cl-mg-gas); _phase:cl-mg:gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(Cl) 0–1 | 0 | 1 |
| [HCP_A3](#phase-cl-mg-hcp-a3); _phase:cl-mg:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1468 K, x(Cl) 0–0 | 0 | 1 |
| [ION](#phase-cl-mg-ion); _phase:cl-mg:ion_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 922.66–1678.42 K, x(Cl) 0–0.66576 | 0 | 1 |
| [LIQUID](#phase-cl-mg-liquid); _phase:cl-mg:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 987–1649.5 K, x(Cl) 0.66667–0.66667 | 0 | 1 |
| [MGCL2_C19](#phase-cl-mg-mgcl2-c19); _phase:cl-mg:mgcl2-c19_ | CdCl2 · C19 · hR3 · R-3m (166) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–987 K, x(Cl) 0.66667–0.66667 | 0 | 1 |

## BCC_A2 (Cl–Mg)

- Id: `phase:cl-mg:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stoichiometry: Mg 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:bcc-a2)

Names (2): _corpus: _corpus:phase:cl-mg:bcc-a2  
_tdb: _tdb:MgCl-18McM.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): BCC_A2, type code %B, sha256 `dd3a362d0d030ecd…`

~~~~text
48: PHASE BCC_A2 %B 2 1 3 !
49: CONST BCC_A2 : MG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## FCC_A1 (Cl–Mg)

- Id: `phase:cl-mg:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stoichiometry: Mg 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:fcc-a1)

Names (2): _corpus: _corpus:phase:cl-mg:fcc-a1  
_tdb: _tdb:MgCl-18McM.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): FCC_A1, type code %A, sha256 `dd3a362d0d030ecd…`

~~~~text
43: PHASE FCC_A1 %A 2 1 1 !
44: CONST FCC_A1 : MG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## GAS (Cl–Mg)

- Id: `phase:cl-mg:gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(Cl) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:gas)

Names (2): _corpus: _corpus:phase:cl-mg:gas  
_tdb: _tdb:MgCl-18McM.tdb:GAS  


### TDB models of GAS (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): GAS, type code %, sha256 `dd3a362d0d030ecd…`

~~~~text
61: PHASE GAS:G % 1 1 !
62: CONST GAS:G : CL CL2 MG MG2 MGCL MGCL2 MG2CL4 : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## HCP_A3 (Cl–Mg)

- Id: `phase:cl-mg:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stoichiometry: Mg 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–1468 K, x(Cl) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:hcp-a3)

Names (2): _corpus: _corpus:phase:cl-mg:hcp-a3  
_tdb: _tdb:MgCl-18McM.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): HCP_A3, type code %A, sha256 `dd3a362d0d030ecd…`

~~~~text
53: PHASE HCP_A3 %A 2 1 0.5 !
54: CONST HCP_A3 : MG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## ION (Cl–Mg)

- Id: `phase:cl-mg:ion`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 922.66–1678.42 K, x(Cl) 0–0.66576
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:ion)

Names (2): _corpus: _corpus:phase:cl-mg:ion  
_tdb: _tdb:MgCl-18McM.tdb:ION  


### TDB models of ION (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): ION, type code %, sha256 `dd3a362d0d030ecd…`

~~~~text
35: PHASE ION:Y % 2 1 1 !
36: CONST ION:Y : MG+2 : CL-1 VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## LIQUID (Cl–Mg)

- Id: `phase:cl-mg:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 987–1649.5 K, x(Cl) 0.66667–0.66667
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:liquid)

Names (2): _corpus: _corpus:phase:cl-mg:liquid  
_tdb: _tdb:MgCl-18McM.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): LIQUID, type code %, sha256 `dd3a362d0d030ecd…`

~~~~text
38: PHASE LIQUID:L % 1 1 !
39: CONST LIQUID:L : MG MGCL2 : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
_assessment that models this phase_

## MGCL2_C19 (Cl–Mg)

- Id: `phase:cl-mg:mgcl2-c19`; status `assigned`
- Structure: CdCl2 · C19 · hR3 · R-3m (166); type `st:c19-cdcl2-hr3`; tier A: standard phase name; confidence high
- Stoichiometry: Cl 0.6667, Mg 0.3333
- Stability: stable in 1 of 1 calculated diagram(s): 300–987 K, x(Cl) 0.66667–0.66667
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cl-mg:mgcl2-c19)

Names (2): _corpus: _corpus:phase:cl-mg:mgcl2-c19  
_tdb: _tdb:MgCl-18McM.tdb:MGCL2_C19  


### TDB models of MGCL2_C19 (1): PHASE and CONSTITUENT statements as written

[MgCl-18McM.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgCl-18McM.tdb): MGCL2_C19, type code %, sha256 `dd3a362d0d030ecd…`

~~~~text
58: PHASE MGCL2_C19 % 2 1 2 !
59: CONST MGCL2_C19 : MG : CL : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.solener.2018.06.013](https://doi.org/10.1016/j.solener.2018.06.013) J.W. McMurray, S.S. Raiman, Solar Energy, 170, 1039-42(2018).  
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
