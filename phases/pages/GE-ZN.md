# Ge–Zn phases

> Ge–Zn system: 5 phases (tier A 4, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/GE-ZN.html · Markdown: https://data.orchid-project.org/phases/pages/GE-ZN.md

5 phases (tier A 4, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=GE-ZN) · [full JSON](https://data.orchid-project.org/phases/systems/GE-ZN.json) · [Ge–Zn system page](https://data.orchid-project.org/systems/GE-ZN.html) · [Markdown](https://data.orchid-project.org/phases/pages/GE-ZN.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Ge–Zn system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [DIAMOND_A4](#phase-ge-zn-a4-diamond); _phase:ge-zn:a4-diamond_ | C (diamond) · A4 · cF8 · Fd-3m (227) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–1211.4 K, x(Zn) 0–5e-05 | 0 | 2 |
| [BCC_A2](#phase-ge-zn-bcc-a2); _phase:ge-zn:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [FCC_A1](#phase-ge-zn-fcc-a1); _phase:ge-zn:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [HCP_A3](#phase-ge-zn-hcp-a3); _phase:ge-zn:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–2499.81 K, x(Zn) 1–1 | 0 | 2 |
| [LIQUID](#phase-ge-zn-liquid); _phase:ge-zn:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 664.81–2500 K, x(Zn) 0–1 | 0 | 2 |

## DIAMOND_A4 (Ge–Zn)

- Id: `phase:ge-zn:a4-diamond`; status `assigned`
- Structure: C (diamond) · A4 · cF8 · Fd-3m (227); type `st:a4-c-diamond-cf8`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–1211.4 K, x(Zn) 0–5e-05
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ge-zn:a4-diamond)

Names (3): _corpus: _corpus:phase:ge-zn:a4-diamond  
_tdb: _tdb:GeZn-03Che-LB.tdb:DIAMOND_A4, tdb:GeZn-89Che.tdb:DIAMOND_A4  


### TDB models of DIAMOND_A4 (2): PHASE and CONSTITUENT statements as written

[GeZn-03Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-03Che-LB.tdb): DIAMOND_A4, type code %, sha256 `eac76f0a808f529c…`

~~~~text
46: PHASE DIAMOND_A4 % 1 1 !
47: CONST DIAMOND_A4 : GE% ZN : !
~~~~

[GeZn-89Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-89Che.tdb): DIAMOND_A4, type code %, sha256 `82637bca7e7da3ea…`

~~~~text
40: PHASE DIAMOND_A4 % 1 1 !
41: CONST DIAMOND_A4 : GE% ZN : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0040-6031(89)87148-5](https://doi.org/10.1016/0040-6031%2889%2987148-5) Pierre-Yves Chewvalier, A thermodynamic evaluation of the Ge-In, Ge-Pb, Ge-Sb, Ge-Tl and Ge-Zn systems, Thermochimica Acta 155, 227-240 (1989).  
_assessment that models this phase_

## BCC_A2 (Ge–Zn)

- Id: `phase:ge-zn:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ge-zn:bcc-a2)

Names (3): _corpus: _corpus:phase:ge-zn:bcc-a2  
_tdb: _tdb:GeZn-03Che-LB.tdb:BCC_A2, tdb:GeZn-89Che.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[GeZn-03Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-03Che-LB.tdb): BCC_A2, type code %B, sha256 `eac76f0a808f529c…`

~~~~text
36: PHASE BCC_A2 %B 2 1 3 !
37: CONST BCC_A2 : GE ZN : VA : !
~~~~

[GeZn-89Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-89Che.tdb): BCC_A2, type code %B, sha256 `82637bca7e7da3ea…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : GE ZN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0040-6031(89)87148-5](https://doi.org/10.1016/0040-6031%2889%2987148-5) Pierre-Yves Chewvalier, A thermodynamic evaluation of the Ge-In, Ge-Pb, Ge-Sb, Ge-Tl and Ge-Zn systems, Thermochimica Acta 155, 227-240 (1989).  
_assessment that models this phase_

## FCC_A1 (Ge–Zn)

- Id: `phase:ge-zn:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ge-zn:fcc-a1)

Names (3): _corpus: _corpus:phase:ge-zn:fcc-a1  
_tdb: _tdb:GeZn-03Che-LB.tdb:FCC_A1, tdb:GeZn-89Che.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[GeZn-03Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-03Che-LB.tdb): FCC_A1, type code %A, sha256 `eac76f0a808f529c…`

~~~~text
31: PHASE FCC_A1 %A 2 1 1 !
32: CONST FCC_A1 : GE ZN : VA : !
~~~~

[GeZn-89Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-89Che.tdb): FCC_A1, type code %A, sha256 `82637bca7e7da3ea…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : GE ZN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0040-6031(89)87148-5](https://doi.org/10.1016/0040-6031%2889%2987148-5) Pierre-Yves Chewvalier, A thermodynamic evaluation of the Ge-In, Ge-Pb, Ge-Sb, Ge-Tl and Ge-Zn systems, Thermochimica Acta 155, 227-240 (1989).  
_assessment that models this phase_

## HCP_A3 (Ge–Zn)

- Id: `phase:ge-zn:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–2499.81 K, x(Zn) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ge-zn:hcp-a3)

Names (3): _corpus: _corpus:phase:ge-zn:hcp-a3  
_tdb: _tdb:GeZn-03Che-LB.tdb:HCP_A3, tdb:GeZn-89Che.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[GeZn-03Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-03Che-LB.tdb): HCP_A3, type code %A, sha256 `eac76f0a808f529c…`

~~~~text
41: PHASE HCP_A3 %A 2 1 0.5 !
42: CONST HCP_A3 : GE ZN% : VA: !
~~~~

[GeZn-89Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-89Che.tdb): HCP_A3, type code %A, sha256 `82637bca7e7da3ea…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : GE ZN% : VA: !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0040-6031(89)87148-5](https://doi.org/10.1016/0040-6031%2889%2987148-5) Pierre-Yves Chewvalier, A thermodynamic evaluation of the Ge-In, Ge-Pb, Ge-Sb, Ge-Tl and Ge-Zn systems, Thermochimica Acta 155, 227-240 (1989).  
_assessment that models this phase_

## LIQUID (Ge–Zn)

- Id: `phase:ge-zn:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 664.81–2500 K, x(Zn) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:ge-zn:liquid)

Names (3): _corpus: _corpus:phase:ge-zn:liquid  
_tdb: _tdb:GeZn-03Che-LB.tdb:LIQUID, tdb:GeZn-89Che.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[GeZn-03Che-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-03Che-LB.tdb): LIQUID, type code %, sha256 `eac76f0a808f529c…`

~~~~text
26: PHASE LIQUID:L % 1 1 !
27: CONST LIQUID:L : GE ZN : !
~~~~

[GeZn-89Che.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/GeZn-89Che.tdb): LIQUID, type code %, sha256 `82637bca7e7da3ea…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : GE ZN : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/0040-6031(89)87148-5](https://doi.org/10.1016/0040-6031%2889%2987148-5) Pierre-Yves Chewvalier, A thermodynamic evaluation of the Ge-In, Ge-Pb, Ge-Sb, Ge-Tl and Ge-Zn systems, Thermochimica Acta 155, 227-240 (1989).  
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
