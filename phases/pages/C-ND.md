# C–Nd phases

> C–Nd system: 9 phases (tier A 8, liquid 1); 6 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/C-ND.html · Markdown: https://data.orchid-project.org/phases/pages/C-ND.md

9 phases (tier A 8, liquid 1); 6 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=C-ND) · [full JSON](https://data.orchid-project.org/phases/systems/C-ND.json) · [Markdown](https://data.orchid-project.org/phases/pages/C-ND.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the C–Nd system (9)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [DIAMOND_A4](#phase-c-nd-a4-diamond); _phase:c-nd:a4-diamond_ | C (diamond) · A4 · cF8 · Fd-3m (227) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [GRAPHITE_A9](#phase-c-nd-a9-graphite); _phase:c-nd:a9-graphite_ | C (graphite) · A9 · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–4000 K, x(C) 1–1 | 0 | 1 |
| [BCC_A2](#phase-c-nd-bcc-a2); _phase:c-nd:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1122.14–3999.64 K, x(C) 0–0.00169 | 0 | 1 |
| [DHCP](#phase-c-nd-dhcp-a3); _phase:c-nd:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1250.83 K, x(C) 0–0 | 0 | 1 |
| [FCC_A1](#phase-c-nd-fcc-a1); _phase:c-nd:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [HCP_A3](#phase-c-nd-hcp-a3); _phase:c-nd:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-c-nd-liquid); _phase:c-nd:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 988.01–4000 K, x(C) 0–0.84942 | 0 | 1 |
| [ND2C3_D5C](#phase-c-nd-nd2c3-d5c); _phase:c-nd:nd2c3-d5c_ | Pu2C3 · D5_c · cI40 · I-43d (220) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1847.95 K, x(C) 0.59251–0.6 | 0 | 1 |
| [NDC2_C11A](#phase-c-nd-ndc2-c11a); _phase:c-nd:ndc2-c11a_ | CaC2 · C11_a · tI6 · I4/mmm (139) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1432.44–2563.6 K, x(C) 0.65687–0.66613 | 0 | 1 |

## DIAMOND_A4 (C–Nd)

- Id: `phase:c-nd:a4-diamond`; status `assigned`
- Structure: C (diamond) · A4 · cF8 · Fd-3m (227); type `st:a4-c-diamond-cf8`; tier A: standard phase name; confidence high
- Stoichiometry: C 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:a4-diamond)

Names (2): _corpus: _corpus:phase:c-nd:a4-diamond  
_tdb: _tdb:NdC-15Bia.tdb:DIAMOND_A4  


### TDB models of DIAMOND_A4 (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): DIAMOND_A4, type code %, sha256 `656f442035930229…`

~~~~text
56: PHASE DIAMOND_A4 % 1 1 !
57: CONST DIAMOND_A4 : C : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## GRAPHITE_A9 (C–Nd)

- Id: `phase:c-nd:a9-graphite`; status `assigned`
- Structure: C (graphite) · A9 · hP4 · P6_3/mmc (194); type `st:a9-c-graphite-hp4`; tier A: standard phase name; confidence high
- Stoichiometry: C 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–4000 K, x(C) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:a9-graphite)

Names (2): _corpus: _corpus:phase:c-nd:a9-graphite  
_tdb: _tdb:NdC-15Bia.tdb:GRAPHITE_A9  


### TDB models of GRAPHITE_A9 (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): GRAPHITE_A9, type code %, sha256 `656f442035930229…`

~~~~text
61: PHASE GRAPHITE_A9 % 1 1 !
62: CONST GRAPHITE_A9 : C : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## BCC_A2 (C–Nd)

- Id: `phase:c-nd:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1122.14–3999.64 K, x(C) 0–0.00169
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:bcc-a2)

Names (2): _corpus: _corpus:phase:c-nd:bcc-a2  
_tdb: _tdb:NdC-15Bia.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): BCC_A2, type code %B, sha256 `656f442035930229…`

~~~~text
41: PHASE BCC_A2 %B 2 1 3 !
42: CONST BCC_A2 : ND : C VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## DHCP (C–Nd)

- Id: `phase:c-nd:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stoichiometry: Nd 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–1250.83 K, x(C) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:dhcp-a3)

Names (2): _corpus: _corpus:phase:c-nd:dhcp-a3  
_tdb: _tdb:NdC-15Bia.tdb:DHCP  


### TDB models of DHCP (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): DHCP, type code %, sha256 `656f442035930229…`

~~~~text
51: PHASE DHCP % 1 1 !
52: CONST DHCP : ND : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## FCC_A1 (C–Nd)

- Id: `phase:c-nd:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:fcc-a1)

Names (2): _corpus: _corpus:phase:c-nd:fcc-a1  
_tdb: _tdb:NdC-15Bia.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): FCC_A1, type code %A, sha256 `656f442035930229…`

~~~~text
36: PHASE FCC_A1 %A 2 1 1 !
37: CONST FCC_A1 : ND : C VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## HCP_A3 (C–Nd)

- Id: `phase:c-nd:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:hcp-a3)

Names (2): _corpus: _corpus:phase:c-nd:hcp-a3  
_tdb: _tdb:NdC-15Bia.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): HCP_A3, type code %A, sha256 `656f442035930229…`

~~~~text
46: PHASE HCP_A3 %A 2 1 0.5 !
47: CONST HCP_A3 : ND : C VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## LIQUID (C–Nd)

- Id: `phase:c-nd:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 988.01–4000 K, x(C) 0–0.84942
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:liquid)

Names (2): _corpus: _corpus:phase:c-nd:liquid  
_tdb: _tdb:NdC-15Bia.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): LIQUID, type code %, sha256 `656f442035930229…`

~~~~text
31: PHASE LIQUID:L % 1 1 !
32: CONST LIQUID:L : C ND : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## ND2C3_D5C (C–Nd)

- Id: `phase:c-nd:nd2c3-d5c`; status `assigned`
- Structure: Pu2C3 · D5_c · cI40 · I-43d (220); type `st:d5-c-pu2c3-ci40`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1847.95 K, x(C) 0.59251–0.6
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:nd2c3-d5c)

Names (2): _corpus: _corpus:phase:c-nd:nd2c3-d5c  
_tdb: _tdb:NdC-15Bia.tdb:ND2C3_D5C  


### TDB models of ND2C3_D5C (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): ND2C3_D5C, type code %, sha256 `656f442035930229…`

~~~~text
66: PHASE ND2C3_D5C % 2 2 3 !
67: CONST ND2C3_D5C : ND : C% VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
_assessment that models this phase_

## NDC2_C11A (C–Nd)

- Id: `phase:c-nd:ndc2-c11a`; status `assigned`
- Structure: CaC2 · C11_a · tI6 · I4/mmm (139); type `st:c11-a-cac2-ti6`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1432.44–2563.6 K, x(C) 0.65687–0.66613
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:c-nd:ndc2-c11a)

Names (2): _corpus: _corpus:phase:c-nd:ndc2-c11a  
_tdb: _tdb:NdC-15Bia.tdb:NDC2_C11A  


### TDB models of NDC2_C11A (1): PHASE and CONSTITUENT statements as written

[NdC-15Bia.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NdC-15Bia.tdb): NDC2_C11A, type code %, sha256 `656f442035930229…`

~~~~text
71: PHASE NDC2_C11A % 2 1 2 !
72: CONST NDC2_C11A : ND : C% VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2015.10.001](https://doi.org/10.1016/j.calphad.2015.10.001) Y. Bian, K. Tang, G. Tranell, Calphad, 51, 206-10(2015).  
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
