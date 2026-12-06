# B–Zn phases

> B–Zn system: 7 phases (tier A 3, liquid 1, gas 1, needs_review 2); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/B-ZN.html · Markdown: https://data.orchid-project.org/phases/pages/B-ZN.md

7 phases (tier A 3, liquid 1, gas 1, needs_review 2); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=B-ZN) · [full JSON](https://data.orchid-project.org/phases/systems/B-ZN.json) · [B–Zn system page](https://data.orchid-project.org/systems/B-ZN.html) · [Markdown](https://data.orchid-project.org/phases/pages/B-ZN.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the B–Zn system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [ALPHA_RHOMBO_B](#phase-b-zn-b-alpha-rhombo); _phase:b-zn:b-alpha-rhombo_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 300–1388 K, x(B) 1–1 | 0 | 1 |
| [BETA_RHOMBO_B](#phase-b-zn-b-beta-rhombo); _phase:b-zn:b-beta-rhombo_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 1388–2351.05 K, x(B) 1–1 | 0 | 1 |
| [BCC_A2](#phase-b-zn-bcc-a2); _phase:b-zn:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-b-zn-fcc-a1); _phase:b-zn:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [GAS](#phase-b-zn-gas); _phase:b-zn:gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 1179.72–4000 K, x(B) 0–0.50447 | 0 | 1 |
| [HCP_A3](#phase-b-zn-hcp-a3); _phase:b-zn:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1147.68 K, x(B) 0–0 | 0 | 1 |
| [LIQUID](#phase-b-zn-liquid); _phase:b-zn:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 692.68–4000 K, x(B) 0–1 | 0 | 1 |

## ALPHA_RHOMBO_B (B–Zn)

- Id: `phase:b-zn:b-alpha-rhombo`; status `needs_review`
- No structure assigned. Why: name_has_descriptive_tokens:RHOMBO; no_structure_token
- Candidate (sgte_mmc2): alpha-B · hR12 · R-3m (166) — Hallstedt 2025 mmc2 row for ALPHA_RHOMBO_B: Si_nB
- Candidate (tdb_comment): alpha-B · hR12 · R-3m — ZnB-13Che.tdb: 'Prototype alpha-B (hR12, R-3m)'
- Stoichiometry: B 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–1388 K, x(B) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:b-alpha-rhombo)

Names (2): _corpus: _corpus:phase:b-zn:b-alpha-rhombo  
_tdb: _tdb:ZnB-13Che.tdb:ALPHA_RHOMBO_B  


### TDB models of ALPHA_RHOMBO_B (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): ALPHA_RHOMBO_B, type code %, sha256 `05adccd1368b4262…`

~~~~text
44: PHASE ALPHA_RHOMBO_B % 1 1 !
45: CONST ALPHA_RHOMBO_B : B : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## BETA_RHOMBO_B (B–Zn)

- Id: `phase:b-zn:b-beta-rhombo`; status `needs_review`
- No structure assigned. Why: name_has_descriptive_tokens:RHOMBO; no_structure_token
- Candidate (sgte_mmc2): beta-B · hR105 · R-3m (166) — Hallstedt 2025 mmc2 row for BETA_RHOMBO_B: beta-B
- Candidate (tdb_comment): beta-B · hR105 · R-3m — ZnB-13Che.tdb: 'Prototype beta-B (hR105, R-3m)'
- Stoichiometry: B 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 1388–2351.05 K, x(B) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:b-beta-rhombo)

Names (2): _corpus: _corpus:phase:b-zn:b-beta-rhombo  
_tdb: _tdb:ZnB-13Che.tdb:BETA_RHOMBO_B  


### TDB models of BETA_RHOMBO_B (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): BETA_RHOMBO_B, type code %, sha256 `05adccd1368b4262…`

~~~~text
49: PHASE BETA_RHOMBO_B % 1 1 !
50: CONST BETA_RHOMBO_B : B : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## BCC_A2 (B–Zn)

- Id: `phase:b-zn:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stoichiometry: Zn 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:bcc-a2)

Names (2): _corpus: _corpus:phase:b-zn:bcc-a2  
_tdb: _tdb:ZnB-13Che.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): BCC_A2, type code %B, sha256 `05adccd1368b4262…`

~~~~text
34: PHASE BCC_A2 %B 2 1 3 !
35: CONST BCC_A2 : ZN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## FCC_A1 (B–Zn)

- Id: `phase:b-zn:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stoichiometry: Zn 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:fcc-a1)

Names (2): _corpus: _corpus:phase:b-zn:fcc-a1  
_tdb: _tdb:ZnB-13Che.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): FCC_A1, type code %A, sha256 `05adccd1368b4262…`

~~~~text
29: PHASE FCC_A1 %A 2 1 1 !
30: CONST FCC_A1 : ZN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## GAS (B–Zn)

- Id: `phase:b-zn:gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1179.72–4000 K, x(B) 0–0.50447
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:gas)

Names (2): _corpus: _corpus:phase:b-zn:gas  
_tdb: _tdb:ZnB-13Che.tdb:GAS  


### TDB models of GAS (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): GAS, type code %, sha256 `05adccd1368b4262…`

~~~~text
52: PHASE GAS:G % 1 1 !
53: CONST GAS:G : B B2 ZN : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## HCP_A3 (B–Zn)

- Id: `phase:b-zn:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stoichiometry: Zn 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–1147.68 K, x(B) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:hcp-a3)

Names (2): _corpus: _corpus:phase:b-zn:hcp-a3  
_tdb: _tdb:ZnB-13Che.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): HCP_A3, type code %A, sha256 `05adccd1368b4262…`

~~~~text
39: PHASE HCP_A3 %A 2 1 0.5 !
40: CONST HCP_A3 : ZN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
_assessment that models this phase_

## LIQUID (B–Zn)

- Id: `phase:b-zn:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 692.68–4000 K, x(B) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:b-zn:liquid)

Names (2): _corpus: _corpus:phase:b-zn:liquid  
_tdb: _tdb:ZnB-13Che.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[ZnB-13Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/ZnB-13Che.tdb): LIQUID, type code %, sha256 `05adccd1368b4262…`

~~~~text
24: PHASE LIQUID:L % 1 1 !
25: CONST LIQUID:L : B ZN : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-013-0245-y](https://doi.org/10.1007/s11669-013-0245-y) Zhu Chen, Fucheng Yin, Manxiu Zhao, Zhi Li, Experimental Investigation and Thermodynamic Calculation of the B-Co-Zn Ternary System, J. Phase Equilib. Diffus. 34, 366-374 (2013).  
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
