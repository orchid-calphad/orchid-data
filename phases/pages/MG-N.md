# Mg–N phases

> Mg–N system: 7 phases (tier A 4, liquid 1, gas 2); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/MG-N.html · Markdown: https://data.orchid-project.org/phases/pages/MG-N.md

7 phases (tier A 4, liquid 1, gas 2); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=MG-N) · [full JSON](https://data.orchid-project.org/phases/systems/MG-N.json) · [Mg–N system page](https://data.orchid-project.org/systems/MG-N.html) · [Markdown](https://data.orchid-project.org/phases/pages/MG-N.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Mg–N system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-mg-n-bcc-a2); _phase:mg-n:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-mg-n-fcc-a1); _phase:mg-n:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [GAS](#phase-mg-n-gas); _phase:mg-n:gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 0–1 | 0 | 1 |
| [HCP_A3](#phase-mg-n-hcp-a3); _phase:mg-n:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–923 K, x(N) 0–0 | 0 | 1 |
| [LIQUID](#phase-mg-n-liquid); _phase:mg-n:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 923–1367.53 K, x(N) 0–0 | 0 | 1 |
| [MG3N2_D53](#phase-mg-n-mg3n2-d53); _phase:mg-n:mg3n2-d53_ | Mn2O3 · D5_3 · cI80 · Ia-3 (206) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 0.4–0.4 | 0 | 1 |
| [N2GAS](#phase-mg-n-n2gas); _phase:mg-n:n2gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 300–1155 K, x(N) 1–1 | 0 | 1 |

## BCC_A2 (Mg–N)

- Id: `phase:mg-n:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:bcc-a2)

Names (2): _corpus: _corpus:phase:mg-n:bcc-a2  
_tdb: _tdb:MgN-15Hal.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): BCC_A2, type code %B, sha256 `63a2d26a1efceb42…`

~~~~text
42: PHASE BCC_A2 %B 2 1 3 !
43: CONST BCC_A2 : MG : N VA% : !
~~~~

## FCC_A1 (Mg–N)

- Id: `phase:mg-n:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:fcc-a1)

Names (2): _corpus: _corpus:phase:mg-n:fcc-a1  
_tdb: _tdb:MgN-15Hal.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): FCC_A1, type code %A, sha256 `63a2d26a1efceb42…`

~~~~text
37: PHASE FCC_A1 %A 2 1 1 !
38: CONST FCC_A1 : MG : N VA% : !
~~~~

## GAS (Mg–N)

- Id: `phase:mg-n:gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:gas)

Names (2): _corpus: _corpus:phase:mg-n:gas  
_tdb: _tdb:MgN-15Hal.tdb:GAS  


### TDB models of GAS (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): GAS, type code %, sha256 `63a2d26a1efceb42…`

~~~~text
58: PHASE GAS:G % 1 1 !
59: CONST GAS:G : MG MG2 N N2 N3 : !
~~~~

## HCP_A3 (Mg–N)

- Id: `phase:mg-n:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–923 K, x(N) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:hcp-a3)

Names (2): _corpus: _corpus:phase:mg-n:hcp-a3  
_tdb: _tdb:MgN-15Hal.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): HCP_A3, type code %A, sha256 `63a2d26a1efceb42…`

~~~~text
47: PHASE HCP_A3 %A 2 1 0.5 !
48: CONST HCP_A3 : MG : N VA% : !
~~~~

## LIQUID (Mg–N)

- Id: `phase:mg-n:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 923–1367.53 K, x(N) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:liquid)

Names (2): _corpus: _corpus:phase:mg-n:liquid  
_tdb: _tdb:MgN-15Hal.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): LIQUID, type code %, sha256 `63a2d26a1efceb42…`

~~~~text
32: PHASE LIQUID:L % 1 1 !
33: CONST LIQUID:L : MG N : !
~~~~

## MG3N2_D53 (Mg–N)

- Id: `phase:mg-n:mg3n2-d53`; status `assigned`
- Structure: Mn2O3 · D5_3 · cI80 · Ia-3 (206); type `st:d5-3-mn2o3-ci80`; tier A: standard phase name; confidence high
- Caveat: DFT agrees: on-hull mp-aaaaachz and oqmd-4338, space group 206
- Stoichiometry: Mg 0.6000, N 0.4000
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(N) 0.4–0.4
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:mg3n2-d53)

Names (4): _corpus: _corpus:phase:mg-n:mg3n2-d53  
_mp: _mp:mp-aaaaachz  
_oqmd: _oqmd:oqmd-4338  
_tdb: _tdb:MgN-15Hal.tdb:MG3N2_D53  


### TDB models of MG3N2_D53 (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): MG3N2_D53, type code %, sha256 `63a2d26a1efceb42…`

~~~~text
52: PHASE MG3N2_D53 % 2 3 2 !
53: CONST MG3N2_D53 : MG : N : !
~~~~

## N2GAS (Mg–N)

- Id: `phase:mg-n:n2gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1155 K, x(N) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mg-n:n2gas)

Names (2): _corpus: _corpus:phase:mg-n:n2gas  
_tdb: _tdb:MgN-15Hal.tdb:N2GAS  


### TDB models of N2GAS (1): PHASE and CONSTITUENT statements as written

[MgN-15Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MgN-15Hal.tdb): N2GAS, type code %, sha256 `63a2d26a1efceb42…`

~~~~text
55: PHASE N2GAS % 1 1 !
56: CONST N2GAS : N2 : !
~~~~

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
