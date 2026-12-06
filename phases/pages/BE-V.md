# Be–V phases

> Be–V system: 7 phases (tier A 5, liquid 1, needs_review 1); 6 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/BE-V.html · Markdown: https://data.orchid-project.org/phases/pages/BE-V.md

7 phases (tier A 5, liquid 1, needs_review 1); 6 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=BE-V) · [full JSON](https://data.orchid-project.org/phases/systems/BE-V.json) · [Be–V system page](https://data.orchid-project.org/systems/BE-V.html) · [Markdown](https://data.orchid-project.org/phases/pages/BE-V.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Be–V system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-be-v-bcc-a2); _phase:be-v:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–3999.8 K, x(V) 0–1 | 0 | 1 |
| [BE12V_D2B](#phase-be-v-be12v-d2b); _phase:be-v:be12v-d2b_ | Mn12Th · D2_b · tI26 · I4/mmm (139) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1967.69 K, x(V) 0.07692–0.07692 | 2 | 1 |
| [BE17V2](#phase-be-v-be17v2); _phase:be-v:be17v2_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 300–1561.89 K, x(V) 0.10526–0.10526 | 0 | 1 |
| [BE2V_C14](#phase-be-v-be2v-c14); _phase:be-v:be2v-c14_ | MgZn2 · C14 · hP12 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2181 K, x(V) 0.33333–0.33333 | 2 | 1 |
| [FCC_A1](#phase-be-v-fcc-a1); _phase:be-v:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [HCP_A3](#phase-be-v-hcp-a3); _phase:be-v:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1555.91 K, x(V) 0–0 | 0 | 1 |
| [LIQUID](#phase-be-v-liquid); _phase:be-v:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1557.12–4000 K, x(V) 0–1 | 0 | 1 |

## BCC_A2 (Be–V)

- Id: `phase:be-v:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–3999.8 K, x(V) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:bcc-a2)

Names (2): _corpus: _corpus:phase:be-v:bcc-a2  
_tdb: _tdb:BeV-06Nis.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): BCC_A2, type code %B, sha256 `a71e996fa3a5588a…`

~~~~text
31: PHASE BCC_A2 %B 2 1 3 !
32: CONST BCC_A2 : BE% V% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase_

## BE12V_D2B (Be–V)

- Id: `phase:be-v:be12v-d2b`; status `assigned`
- Structure: Mn12Th · D2_b · tI26 · I4/mmm (139); type `st:d2-b-mn12th-ti26`; tier A: standard phase name; confidence high
- Stoichiometry: Be 0.9231, V 0.0769
- Stability: stable in 1 of 1 calculated diagram(s): 300–1967.69 K, x(V) 0.07692–0.07692
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:be12v-d2b)

Names (3): _corpus: _corpus:phase:be-v:be12v-d2b  
_paper: _paper:10.2320/jinstmet.70.122:Be12V  
_tdb: _tdb:BeV-06Nis.tdb:BE12V_D2B  


### TDB models of BE12V_D2B (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): BE12V_D2B, type code %, sha256 `a71e996fa3a5588a…`

~~~~text
41: PHASE BE12V_D2B % 2 12 1 !
42: CONST BE12V_D2B : BE : V : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase; reports values for this phase_

## BE17V2 (Be–V)

- Id: `phase:be-v:be17v2`; status `needs_review`
- No structure assigned. Why: no_on_hull_entry_in_both; no_structure_token; sgte_mmc2_row_incomplete
- Candidate (sgte_mmc2): (Be17V2) — Hallstedt 2025 mmc2 row for BE17V2: Be17V2
- Stoichiometry: Be 0.8947, V 0.1053
- Stability: stable in 1 of 1 calculated diagram(s): 300–1561.89 K, x(V) 0.10526–0.10526
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:be17v2)

Names (2): _corpus: _corpus:phase:be-v:be17v2  
_tdb: _tdb:BeV-06Nis.tdb:BE17V2  


### TDB models of BE17V2 (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): BE17V2, type code %, sha256 `a71e996fa3a5588a…`

~~~~text
46: PHASE BE17V2 % 2 17 2 !
47: CONST BE17V2 : BE : V : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase_

## BE2V_C14 (Be–V)

- Id: `phase:be-v:be2v-c14`; status `assigned`
- Structure: MgZn2 · C14 · hP12 · P6_3/mmc (194); type `st:c14-mgzn2-hp12`; tier A: standard phase name; confidence high
- Caveat: DFT agrees: on-hull mp-aaaaaqrx and oqmd-10909, space group 194
- Stoichiometry: Be 0.6667, V 0.3333
- Stability: stable in 1 of 1 calculated diagram(s): 300–2181 K, x(V) 0.33333–0.33333
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:be2v-c14)

Names (5): _corpus: _corpus:phase:be-v:be2v-c14  
_mp: _mp:mp-aaaaaqrx  
_oqmd: _oqmd:oqmd-10909  
_paper: _paper:10.2320/jinstmet.70.122:Be2V  
_tdb: _tdb:BeV-06Nis.tdb:BE2V_C14  


### TDB models of BE2V_C14 (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): BE2V_C14, type code %, sha256 `a71e996fa3a5588a…`

~~~~text
51: PHASE BE2V_C14 % 2 2 1 !
52: CONST BE2V_C14 : BE : V : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase; reports values for this phase_

## FCC_A1 (Be–V)

- Id: `phase:be-v:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:fcc-a1)

Names (2): _corpus: _corpus:phase:be-v:fcc-a1  
_tdb: _tdb:BeV-06Nis.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): FCC_A1, type code %A, sha256 `a71e996fa3a5588a…`

~~~~text
26: PHASE FCC_A1 %A 2 1 1 !
27: CONST FCC_A1 : BE V : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase_

## HCP_A3 (Be–V)

- Id: `phase:be-v:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1555.91 K, x(V) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:hcp-a3)

Names (2): _corpus: _corpus:phase:be-v:hcp-a3  
_tdb: _tdb:BeV-06Nis.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): HCP_A3, type code %A, sha256 `a71e996fa3a5588a…`

~~~~text
36: PHASE HCP_A3 %A 2 1 0.5 !
37: CONST HCP_A3 : BE% V : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
_assessment that models this phase_

## LIQUID (Be–V)

- Id: `phase:be-v:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1557.12–4000 K, x(V) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:be-v:liquid)

Names (2): _corpus: _corpus:phase:be-v:liquid  
_tdb: _tdb:BeV-06Nis.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[BeV-06Nis.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/BeV-06Nis.tdb): LIQUID, type code %, sha256 `a71e996fa3a5588a…`

~~~~text
21: PHASE LIQUID:L % 1 1 !
22: CONST LIQUID:L : BE V : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.2320/jinstmet.70.122](https://doi.org/10.2320/jinstmet.70.122) Masatoshi Nishimura, Tatsuya Tokunaga, Hiroshi Ohtani, Mitsuhiro Hasebe, Thermodynamic Calculation of Phase Equilibria in the Be-Ti-V Ternary System, J. Japan Inst. Metals 70, 122-125 (2006).  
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
