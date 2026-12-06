# Bi–Hg phases

> Bi–Hg system: 6 phases (tier A 5, liquid 1); 2 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/BI-HG.html · Markdown: https://data.orchid-project.org/phases/pages/BI-HG.md

6 phases (tier A 5, liquid 1); 2 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=BI-HG) · [full JSON](https://data.orchid-project.org/phases/systems/BI-HG.json) · [Bi–Hg system page](https://data.orchid-project.org/systems/BI-HG.html) · [Markdown](https://data.orchid-project.org/phases/pages/BI-HG.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Bi–Hg system (6)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [RHOMBO_A10](#phase-bi-hg-a10-rhombo); _phase:bi-hg:a10-rhombo_ | alpha-Hg · A10 · hR1 · R-3m (166) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [RHOMBOHEDRAL_A7](#phase-bi-hg-a7-rhombohedral); _phase:bi-hg:a7-rhombohedral_ | alpha-As · A7 · hR2 · R-3m (166) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–544.55 K, x(Hg) 0–0 | 0 | 2 |
| [BCC_A2](#phase-bi-hg-bcc-a2); _phase:bi-hg:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [FCC_A1](#phase-bi-hg-fcc-a1); _phase:bi-hg:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [HCP_A3](#phase-bi-hg-hcp-a3); _phase:bi-hg:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [LIQUID](#phase-bi-hg-liquid); _phase:bi-hg:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 300–2500 K, x(Hg) 0–1 | 3 | 2 |

## RHOMBO_A10 (Bi–Hg)

- Id: `phase:bi-hg:a10-rhombo`; status `assigned`
- Structure: alpha-Hg · A10 · hR1 · R-3m (166); type `st:a10-alpha-hg-hr1`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:a10-rhombo)

Names (3): _corpus: _corpus:phase:bi-hg:a10-rhombo  
_tdb: _tdb:BiHg-02Mai.tdb:RHOMBO_A10, tdb:BiHg-80Che-LB.tdb:RHOMBO_A10  


### TDB models of RHOMBO_A10 (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): RHOMBO_A10, type code %, sha256 `3cae368ff4a9f2bd…`

~~~~text
45: PHASE RHOMBO_A10 % 1 1 !
46: CONST RHOMBO_A10 : BI HG% : !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): RHOMBO_A10, type code %, sha256 `a10ad94ad23b9638…`

~~~~text
46: PHASE RHOMBO_A10 % 1 1 !
47: CONST RHOMBO_A10 : HG : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase_

## RHOMBOHEDRAL_A7 (Bi–Hg)

- Id: `phase:bi-hg:a7-rhombohedral`; status `assigned`
- Structure: alpha-As · A7 · hR2 · R-3m (166); type `st:a7-alpha-as-hr2`; tier A: standard phase name; confidence high
- Stoichiometry: Bi 1.0000
- Stability: stable in 2 of 2 calculated diagram(s): 300–544.55 K, x(Hg) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:a7-rhombohedral)

Names (3): _corpus: _corpus:phase:bi-hg:a7-rhombohedral  
_tdb: _tdb:BiHg-02Mai.tdb:RHOMBOHEDRAL_A7, tdb:BiHg-80Che-LB.tdb:RHOMBOHEDRAL_A7  


### TDB models of RHOMBOHEDRAL_A7 (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): RHOMBOHEDRAL_A7, type code %, sha256 `3cae368ff4a9f2bd…`

~~~~text
40: PHASE RHOMBOHEDRAL_A7 % 1 1 !
41: CONST RHOMBOHEDRAL_A7 : BI : !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): RHOMBOHEDRAL_A7, type code %, sha256 `a10ad94ad23b9638…`

~~~~text
41: PHASE RHOMBOHEDRAL_A7 % 1 1 !
42: CONST RHOMBOHEDRAL_A7 : BI : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase_

## BCC_A2 (Bi–Hg)

- Id: `phase:bi-hg:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:bcc-a2)

Names (3): _corpus: _corpus:phase:bi-hg:bcc-a2  
_tdb: _tdb:BiHg-02Mai.tdb:BCC_A2, tdb:BiHg-80Che-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): BCC_A2, type code %B, sha256 `3cae368ff4a9f2bd…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : BI HG : VA : !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): BCC_A2, type code %B, sha256 `a10ad94ad23b9638…`

~~~~text
31: PHASE BCC_A2 %B 2 1 3 !
32: CONST BCC_A2 : BI HG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase_

## FCC_A1 (Bi–Hg)

- Id: `phase:bi-hg:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:fcc-a1)

Names (3): _corpus: _corpus:phase:bi-hg:fcc-a1  
_tdb: _tdb:BiHg-02Mai.tdb:FCC_A1, tdb:BiHg-80Che-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): FCC_A1, type code %A, sha256 `3cae368ff4a9f2bd…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : BI HG : VA : !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): FCC_A1, type code %A, sha256 `a10ad94ad23b9638…`

~~~~text
26: PHASE FCC_A1 %A 2 1 1 !
27: CONST FCC_A1 : BI HG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase_

## HCP_A3 (Bi–Hg)

- Id: `phase:bi-hg:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:hcp-a3)

Names (3): _corpus: _corpus:phase:bi-hg:hcp-a3  
_tdb: _tdb:BiHg-02Mai.tdb:HCP_A3, tdb:BiHg-80Che-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): HCP_A3, type code %A, sha256 `3cae368ff4a9f2bd…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : BI HG : VA: !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): HCP_A3, type code %A, sha256 `a10ad94ad23b9638…`

~~~~text
36: PHASE HCP_A3 %A 2 1 0.5 !
37: CONST HCP_A3 : BI HG : VA: !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase_

## LIQUID (Bi–Hg)

- Id: `phase:bi-hg:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–2500 K, x(Hg) 0–1
- Literature: 3 values (3 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:bi-hg:liquid)

Names (4): _corpus: _corpus:phase:bi-hg:liquid  
_paper: _paper:10.1361/105497102770331578:liquid  
_tdb: _tdb:BiHg-02Mai.tdb:LIQUID, tdb:BiHg-80Che-LB.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[BiHg-02Mai.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-02Mai.tdb): LIQUID, type code %, sha256 `3cae368ff4a9f2bd…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : BI HG : !
~~~~

[BiHg-80Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BiHg-80Che-LB.tdb): LIQUID, type code %, sha256 `a10ad94ad23b9638…`

~~~~text
21: PHASE LIQUID:L % 1 1 !
22: CONST LIQUID:L : BI HG : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1361/105497102770331578](https://doi.org/10.1361/105497102770331578) A. Maitre, J. M. Fiorani, M. Vilasi, Thermodynamic study of phase equilibria in the Pb-Bi-Hg system, JPE 23, 329-338 (2002).  
_assessment that models this phase; reports values for this phase_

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
