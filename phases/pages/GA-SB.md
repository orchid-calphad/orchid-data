# Ga–Sb phases

> Ga–Sb system: 8 phases (tier A 6, liquid 1, gas 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/GA-SB.html · Markdown: https://data.orchid-project.org/phases/pages/GA-SB.md

8 phases (tier A 6, liquid 1, gas 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=GA-SB) · [full JSON](https://data.orchid-project.org/phases/systems/GA-SB.json) · [Ga–Sb system page](https://data.orchid-project.org/systems/GA-SB.html) · [Markdown](https://data.orchid-project.org/phases/pages/GA-SB.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Ga–Sb system (8)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [ORTHORHOMBIC_A11](#phase-ga-sb-a11-orthorhombic); _phase:ga-sb:a11-orthorhombic_ | alpha-Ga · A11 · oC8 · Cmce (64) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–302.91 K, x(Sb) 0–0 | 0 | 2 |
| [RHOMBOHEDRAL_A7](#phase-ga-sb-a7-rhombohedral); _phase:ga-sb:a7-rhombohedral_ | alpha-As · A7 · hR2 · R-3m (166) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–903.78 K, x(Sb) 1–1 | 0 | 2 |
| [ZINCBLENDE_B3](#phase-ga-sb-b3-zincblende); _phase:ga-sb:b3-zincblende_ | ZnS (sphalerite) · B3 · cF8 · F-43m (216) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–982.58 K, x(Sb) 0.5–0.5 | 0 | 2 |
| [BCC_A2](#phase-ga-sb-bcc-a2); _phase:ga-sb:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [FCC_A1](#phase-ga-sb-fcc-a1); _phase:ga-sb:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [GAS](#phase-ga-sb-gas); _phase:ga-sb:gas_ | gas | gas | stable in 2 of 2 calculated diagram(s): 1806.19–2500 K, x(Sb) 0–1 | 0 | 2 |
| [HCP_A3](#phase-ga-sb-hcp-a3); _phase:ga-sb:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [LIQUID](#phase-ga-sb-liquid); _phase:ga-sb:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 302.91–2480 K, x(Sb) 0–1 | 0 | 2 |

## ORTHORHOMBIC_A11 (Ga–Sb)

- Id: `phase:ga-sb:a11-orthorhombic`; status `assigned`
- Structure: alpha-Ga · A11 · oC8 · Cmce (64); type `st:a11-alpha-ga-oc8`; tier A: standard phase name; confidence high
- Stoichiometry: Ga 1.0000
- Stability: stable in 2 of 2 calculated diagram(s): 300–302.91 K, x(Sb) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:a11-orthorhombic)

Names (3): _corpus: _corpus:phase:ga-sb:a11-orthorhombic  
_tdb: _tdb:GaSb-94Ans-LB.tdb:ORTHORHOMBIC_A11, tdb:GaSb-97Xie.tdb:ORTHORHOMBIC_A11  


### TDB models of ORTHORHOMBIC_A11 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): ORTHORHOMBIC_A11, type code %, sha256 `e8edb2feeeca4f9a…`

~~~~text
55: PHASE ORTHORHOMBIC_A11 % 1 1 !
56: CONST ORTHORHOMBIC_A11 : GA : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): ORTHORHOMBIC_A11, type code %, sha256 `acd6f8f0fe5b754f…`

~~~~text
52: PHASE ORTHORHOMBIC_A11 % 1 1 !
53: CONST ORTHORHOMBIC_A11 : GA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## RHOMBOHEDRAL_A7 (Ga–Sb)

- Id: `phase:ga-sb:a7-rhombohedral`; status `assigned`
- Structure: alpha-As · A7 · hR2 · R-3m (166); type `st:a7-alpha-as-hr2`; tier A: standard phase name; confidence high
- Stoichiometry: Sb 1.0000
- Stability: stable in 2 of 2 calculated diagram(s): 300–903.78 K, x(Sb) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:a7-rhombohedral)

Names (3): _corpus: _corpus:phase:ga-sb:a7-rhombohedral  
_tdb: _tdb:GaSb-94Ans-LB.tdb:RHOMBOHEDRAL_A7, tdb:GaSb-97Xie.tdb:RHOMBOHEDRAL_A7  


### TDB models of RHOMBOHEDRAL_A7 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): RHOMBOHEDRAL_A7, type code %, sha256 `e8edb2feeeca4f9a…`

~~~~text
50: PHASE RHOMBOHEDRAL_A7 % 1 1 !
51: CONST RHOMBOHEDRAL_A7 : SB : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): RHOMBOHEDRAL_A7, type code %, sha256 `acd6f8f0fe5b754f…`

~~~~text
47: PHASE RHOMBOHEDRAL_A7 % 1 1 !
48: CONST RHOMBOHEDRAL_A7 : SB : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## ZINCBLENDE_B3 (Ga–Sb)

- Id: `phase:ga-sb:b3-zincblende`; status `assigned`
- Structure: ZnS (sphalerite) · B3 · cF8 · F-43m (216); type `st:b3-zns-sphalerite-cf8`; tier A: standard phase name; confidence high
- Caveat: DFT agrees: on-hull mp-aaaaabsm and oqmd-7552, space group 216
- Stoichiometry: Ga 0.5000, Sb 0.5000
- Stability: stable in 2 of 2 calculated diagram(s): 300–982.58 K, x(Sb) 0.5–0.5
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:b3-zincblende)

Names (5): _corpus: _corpus:phase:ga-sb:b3-zincblende  
_mp: _mp:mp-aaaaabsm  
_oqmd: _oqmd:oqmd-7552  
_tdb: _tdb:GaSb-94Ans-LB.tdb:ZINCBLENDE_B3, tdb:GaSb-97Xie.tdb:ZINCBLENDE_B3  


### TDB models of ZINCBLENDE_B3 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): ZINCBLENDE_B3, type code %, sha256 `e8edb2feeeca4f9a…`

~~~~text
60: PHASE ZINCBLENDE_B3 % 2 1 1 !
61: CONST ZINCBLENDE_B3 : GA : SB : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): ZINCBLENDE_B3, type code %, sha256 `acd6f8f0fe5b754f…`

~~~~text
57: PHASE ZINCBLENDE_B3 % 2 1 1 !
58: CONST ZINCBLENDE_B3 : GA : SB : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## BCC_A2 (Ga–Sb)

- Id: `phase:ga-sb:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:bcc-a2)

Names (3): _corpus: _corpus:phase:ga-sb:bcc-a2  
_tdb: _tdb:GaSb-94Ans-LB.tdb:BCC_A2, tdb:GaSb-97Xie.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): BCC_A2, type code %B, sha256 `e8edb2feeeca4f9a…`

~~~~text
40: PHASE BCC_A2 %B 2 1 3 !
41: CONST BCC_A2 : GA SB : VA : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): BCC_A2, type code %B, sha256 `acd6f8f0fe5b754f…`

~~~~text
37: PHASE BCC_A2 %B 2 1 3 !
38: CONST BCC_A2 : GA SB : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## FCC_A1 (Ga–Sb)

- Id: `phase:ga-sb:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:fcc-a1)

Names (3): _corpus: _corpus:phase:ga-sb:fcc-a1  
_tdb: _tdb:GaSb-94Ans-LB.tdb:FCC_A1, tdb:GaSb-97Xie.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): FCC_A1, type code %A, sha256 `e8edb2feeeca4f9a…`

~~~~text
35: PHASE FCC_A1 %A 2 1 1 !
36: CONST FCC_A1 : GA SB : VA : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): FCC_A1, type code %A, sha256 `acd6f8f0fe5b754f…`

~~~~text
32: PHASE FCC_A1 %A 2 1 1 !
33: CONST FCC_A1 : GA SB : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## GAS (Ga–Sb)

- Id: `phase:ga-sb:gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 1806.19–2500 K, x(Sb) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:gas)

Names (3): _corpus: _corpus:phase:ga-sb:gas  
_tdb: _tdb:GaSb-94Ans-LB.tdb:GAS, tdb:GaSb-97Xie.tdb:GAS  


### TDB models of GAS (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): GAS, type code %, sha256 `e8edb2feeeca4f9a…`

~~~~text
63: PHASE GAS:G % 1 1 !
64: CONST GAS:G : GA GA2 GASB SB SB2 SB3 SB4 : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): GAS, type code %, sha256 `acd6f8f0fe5b754f…`

~~~~text
60: PHASE GAS:G % 1 1 !
61: CONST GAS:G : GA GA2 GASB SB SB2 SB3 SB4 : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## HCP_A3 (Ga–Sb)

- Id: `phase:ga-sb:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:hcp-a3)

Names (3): _corpus: _corpus:phase:ga-sb:hcp-a3  
_tdb: _tdb:GaSb-94Ans-LB.tdb:HCP_A3, tdb:GaSb-97Xie.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): HCP_A3, type code %A, sha256 `e8edb2feeeca4f9a…`

~~~~text
45: PHASE HCP_A3 %A 2 1 0.5 !
46: CONST HCP_A3 : GA SB : VA : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): HCP_A3, type code %A, sha256 `acd6f8f0fe5b754f…`

~~~~text
42: PHASE HCP_A3 %A 2 1 0.5 !
43: CONST HCP_A3 : GA SB : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
_assessment that models this phase_

## LIQUID (Ga–Sb)

- Id: `phase:ga-sb:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 302.91–2480 K, x(Sb) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ga-sb:liquid)

Names (3): _corpus: _corpus:phase:ga-sb:liquid  
_tdb: _tdb:GaSb-94Ans-LB.tdb:LIQUID, tdb:GaSb-97Xie.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[GaSb-94Ans-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-94Ans-LB.tdb): LIQUID, type code %, sha256 `e8edb2feeeca4f9a…`

~~~~text
30: PHASE LIQUID:L % 1 1 !
31: CONST LIQUID:L : GA SB : !
~~~~

[GaSb-97Xie.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GaSb-97Xie.tdb): LIQUID, type code %, sha256 `acd6f8f0fe5b754f…`

~~~~text
27: PHASE LIQUID:L % 1 1 !
28: CONST LIQUID:L : GA SB : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0364-5916(94)90027-2](https://doi.org/10.1016/0364-5916%2894%2990027-2) I. Ansara, C. Chatillon, H.L. Lukas, T. Nishizawa, H. Ohtani, K. Ishida et al., A binary database for III–V compound semiconductor systems, Calphad 18, 177-222 (1994).  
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
