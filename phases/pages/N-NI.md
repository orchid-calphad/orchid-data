# N–Ni phases

> N–Ni system: 6 phases (tier A 3, tier C 1, liquid 1, gas 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/N-NI.html · Markdown: https://data.orchid-project.org/phases/pages/N-NI.md

6 phases (tier A 3, tier C 1, liquid 1, gas 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=N-NI) · [full JSON](https://data.orchid-project.org/phases/systems/N-NI.json) · [N–Ni system page](https://data.orchid-project.org/systems/N-NI.html) · [Markdown](https://data.orchid-project.org/phases/pages/N-NI.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the N–Ni system (6)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-n-ni-bcc-a2); _phase:n-ni:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-n-ni-fcc-a1); _phase:n-ni:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1728.22 K, x(N) 0–2e-05 | 0 | 1 |
| [HCP_A3](#phase-n-ni-hcp-a3); _phase:n-ni:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FE4N_L1](#phase-n-ni-l1-fe4n); _phase:n-ni:l1-fe4n_ | Fe4N · L'1 · cP5 · Pm-3m (221) | tier C: assessor-stated (Hallstedt 2025 crystallographic table) | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-n-ni-liquid); _phase:n-ni:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1728.22–2500 K, x(N) 0–0.0001 | 0 | 1 |
| [N2GAS](#phase-n-ni-n2gas); _phase:n-ni:n2gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 1–1 | 0 | 1 |

## BCC_A2 (N–Ni)

- Id: `phase:n-ni:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:bcc-a2)

Names (2): _corpus: _corpus:phase:n-ni:bcc-a2  
_tdb: _tdb:NiN-91Fer-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): BCC_A2, type code %B, sha256 `da0a51a7e585d7d2…`

~~~~text
37: PHASE BCC_A2 %B 2 1 3 !
38: CONST BCC_A2 : NI : N VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
_assessment that models this phase_

## FCC_A1 (N–Ni)

- Id: `phase:n-ni:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1728.22 K, x(N) 0–2e-05
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:fcc-a1)

Names (2): _corpus: _corpus:phase:n-ni:fcc-a1  
_tdb: _tdb:NiN-91Fer-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): FCC_A1, type code %A, sha256 `da0a51a7e585d7d2…`

~~~~text
32: PHASE FCC_A1 %A 2 1 1 !
33: CONST FCC_A1 : NI : N VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
_assessment that models this phase_

## HCP_A3 (N–Ni)

- Id: `phase:n-ni:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:hcp-a3)

Names (2): _corpus: _corpus:phase:n-ni:hcp-a3  
_tdb: _tdb:NiN-91Fer-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): HCP_A3, type code %, sha256 `da0a51a7e585d7d2…`

~~~~text
42: PHASE HCP_A3 % 2 1 0.5 !
43: CONST HCP_A3 : NI : N VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
_assessment that models this phase_

## FE4N_L1 (N–Ni)

- Id: `phase:n-ni:l1-fe4n`; status `assigned`
- Structure: Fe4N · L'1 · cP5 · Pm-3m (221); type `st:l-1-fe4n-cp5`; tier C: assessor-stated (Hallstedt 2025 crystallographic table); confidence assessor-stated
- Structure source: B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, supplementary crystallographic table (mmc2) [doi:10.1016/j.calphad.2025.102833](https://doi.org/10.1016/j.calphad.2025.102833)
- Caveat: not certain from the name or DFT alone (name_has_descriptive_tokens:FE4N,L1, no_structure_token); structure as stated in the SGTE crystallographic table for this phase name and system
- Stoichiometry: N 0.2000, Ni 0.8000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:l1-fe4n)

Names (2): _corpus: _corpus:phase:n-ni:l1-fe4n  
_tdb: _tdb:NiN-91Fer-LB.tdb:FE4N_L1  


### TDB models of FE4N_L1 (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): FE4N_L1, type code %, sha256 `da0a51a7e585d7d2…`

~~~~text
47: PHASE FE4N_L1 % 2 4 1 !
48: CONST FE4N_L1 : NI : N :!
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
_assessment that models this phase_

## LIQUID (N–Ni)

- Id: `phase:n-ni:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1728.22–2500 K, x(N) 0–0.0001
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:liquid)

Names (2): _corpus: _corpus:phase:n-ni:liquid  
_tdb: _tdb:NiN-91Fer-LB.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): LIQUID, type code %, sha256 `da0a51a7e585d7d2…`

~~~~text
27: PHASE LIQUID:L % 1 1 !
28: CONST LIQUID:L : NI N : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
_assessment that models this phase_

## N2GAS (N–Ni)

- Id: `phase:n-ni:n2gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:n-ni:n2gas)

Names (2): _corpus: _corpus:phase:n-ni:n2gas  
_tdb: _tdb:NiN-91Fer-LB.tdb:N2GAS  


### TDB models of N2GAS (1): PHASE and CONSTITUENT statements as written

[NiN-91Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NiN-91Fer-LB.tdb): N2GAS, type code %, sha256 `da0a51a7e585d7d2…`

~~~~text
50: PHASE N2GAS % 1 1 !
51: CONST N2GAS : N2 : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF00500762](https://doi.org/10.1007/BF00500762) A. Fernandez Guillermet, K. Frisk, Int. J. Thermophys., 12, 417-31(1991).  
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
