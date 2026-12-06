# Nd–U phases

> Nd–U system: 7 phases (tier A 5, liquid 1, needs_review 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/ND-U.html · Markdown: https://data.orchid-project.org/phases/pages/ND-U.md

7 phases (tier A 5, liquid 1, needs_review 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=ND-U) · [full JSON](https://data.orchid-project.org/phases/systems/ND-U.json) · [Nd–U system page](https://data.orchid-project.org/systems/ND-U.html) · [Markdown](https://data.orchid-project.org/phases/pages/ND-U.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Nd–U system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [ORTHORHOMBIC_A20](#phase-nd-u-a20-orthorhombic); _phase:nd-u:a20-orthorhombic_ | alpha-U · A20 · oC4 · Cmcm (63) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–942.02 K, x(U) 1–1 | 0 | 1 |
| [BCC_A2](#phase-nd-u-bcc-a2); _phase:nd-u:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1048.38–1407.99 K, x(U) 0–1 | 0 | 1 |
| [DHCP](#phase-nd-u-dhcp-a3); _phase:nd-u:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1213.25 K, x(U) 0–0 | 0 | 1 |
| [FCC_A1](#phase-nd-u-fcc-a1); _phase:nd-u:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [HCP_A3](#phase-nd-u-hcp-a3); _phase:nd-u:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-nd-u-liquid); _phase:nd-u:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1275.23–4000 K, x(U) 0–1 | 0 | 1 |
| [TETRAGONAL_U](#phase-nd-u-u-tetragonal); _phase:nd-u:u-tetragonal_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 942.02–1403.38 K, x(U) 1–1 | 0 | 1 |

## ORTHORHOMBIC_A20 (Nd–U)

- Id: `phase:nd-u:a20-orthorhombic`; status `assigned`
- Structure: alpha-U · A20 · oC4 · Cmcm (63); type `st:a20-alpha-u-oc4`; tier A: standard phase name; confidence high
- Stoichiometry: U 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–942.02 K, x(U) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:a20-orthorhombic)

Names (2): _corpus: _corpus:phase:nd-u:a20-orthorhombic  
_tdb: _tdb:NdU-15Dot.tdb:ORTHORHOMBIC_A20  


### TDB models of ORTHORHOMBIC_A20 (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): ORTHORHOMBIC_A20, type code %, sha256 `5d1f40ea32be2e6e…`

~~~~text
47: PHASE ORTHORHOMBIC_A20 % 1 1 !
48: CONST ORTHORHOMBIC_A20 : U : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## BCC_A2 (Nd–U)

- Id: `phase:nd-u:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1048.38–1407.99 K, x(U) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:bcc-a2)

Names (2): _corpus: _corpus:phase:nd-u:bcc-a2  
_tdb: _tdb:NdU-15Dot.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): BCC_A2, type code %B, sha256 `5d1f40ea32be2e6e…`

~~~~text
32: PHASE BCC_A2 %B 2 1 3 !
33: CONST BCC_A2 : ND U : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## DHCP (Nd–U)

- Id: `phase:nd-u:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stoichiometry: Nd 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–1213.25 K, x(U) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:dhcp-a3)

Names (2): _corpus: _corpus:phase:nd-u:dhcp-a3  
_tdb: _tdb:NdU-15Dot.tdb:DHCP  


### TDB models of DHCP (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): DHCP, type code %, sha256 `5d1f40ea32be2e6e…`

~~~~text
42: PHASE DHCP % 2 1 0.5 !
43: CONST DHCP : ND : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## FCC_A1 (Nd–U)

- Id: `phase:nd-u:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:fcc-a1)

Names (2): _corpus: _corpus:phase:nd-u:fcc-a1  
_tdb: _tdb:NdU-15Dot.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): FCC_A1, type code %A, sha256 `5d1f40ea32be2e6e…`

~~~~text
27: PHASE FCC_A1 %A 2 1 1 !
28: CONST FCC_A1 : ND U : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## HCP_A3 (Nd–U)

- Id: `phase:nd-u:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:hcp-a3)

Names (2): _corpus: _corpus:phase:nd-u:hcp-a3  
_tdb: _tdb:NdU-15Dot.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): HCP_A3, type code %A, sha256 `5d1f40ea32be2e6e…`

~~~~text
37: PHASE HCP_A3 %A 2 1 0.5 !
38: CONST HCP_A3 : ND U : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## LIQUID (Nd–U)

- Id: `phase:nd-u:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1275.23–4000 K, x(U) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:liquid)

Names (2): _corpus: _corpus:phase:nd-u:liquid  
_tdb: _tdb:NdU-15Dot.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): LIQUID, type code %, sha256 `5d1f40ea32be2e6e…`

~~~~text
22: PHASE LIQUID:L % 1 1 !
23: CONST LIQUID:L : ND U : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
_assessment that models this phase_

## TETRAGONAL_U (Nd–U)

- Id: `phase:nd-u:u-tetragonal`; status `needs_review`
- No structure assigned. Why: name_has_descriptive_tokens:TETRAGONAL; no_structure_token
- Candidate (sgte_mmc2): beta-U · A_b · tP30 · P4_2/mnm (136) — Hallstedt 2025 mmc2 row for TETRAGONAL_U: beta-U
- Candidate (tdb_comment): beta-U · tP30 · P4_2/mnm, SB: A_b — NdU-15Dot.tdb: 'Prototype beta-U (tP30, P4_2/mnm, SB: A_b)'
- Stoichiometry: U 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 942.02–1403.38 K, x(U) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nd-u:u-tetragonal)

Names (2): _corpus: _corpus:phase:nd-u:u-tetragonal  
_tdb: _tdb:NdU-15Dot.tdb:TETRAGONAL_U  


### TDB models of TETRAGONAL_U (1): PHASE and CONSTITUENT statements as written

[NdU-15Dot.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdU-15Dot.tdb): TETRAGONAL_U, type code %, sha256 `5d1f40ea32be2e6e…`

~~~~text
52: PHASE TETRAGONAL_U % 1 1 !
53: CONST TETRAGONAL_U : U : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jnucmat.2014.12.061](https://doi.org/10.1016/j.jnucmat.2014.12.061) Giannina Dottavio, Yves Pontillon, Lionel Desgranges, Christine Guéneau, Renaud C. Belin, Characterising the U–Nd–O miscibility gap by an experimental and a theoretical approach, Journal of Nuclear Materials 458, 394-405 (2015).  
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
