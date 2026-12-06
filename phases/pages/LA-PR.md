# La–Pr phases

> La–Pr system: 4 phases (tier A 3, liquid 1); 4 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/LA-PR.html · Markdown: https://data.orchid-project.org/phases/pages/LA-PR.md

4 phases (tier A 3, liquid 1); 4 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=LA-PR) · [full JSON](https://data.orchid-project.org/phases/systems/LA-PR.json) · [La–Pr system page](https://data.orchid-project.org/systems/LA-PR.html) · [Markdown](https://data.orchid-project.org/phases/pages/LA-PR.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the La–Pr system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-la-pr-bcc-a2); _phase:la-pr:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1031.23–1204 K, x(Pr) 0–1 | 0 | 1 |
| [DHCP](#phase-la-pr-dhcp-a3); _phase:la-pr:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1068 K, x(Pr) 0–1 | 0 | 1 |
| [FCC_A1](#phase-la-pr-fcc-a1); _phase:la-pr:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 549–1134 K, x(Pr) 0–0.52572 | 0 | 1 |
| [LIQUID](#phase-la-pr-liquid); _phase:la-pr:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1193.03–2500 K, x(Pr) 0–1 | 0 | 1 |

## BCC_A2 (La–Pr)

- Id: `phase:la-pr:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1031.23–1204 K, x(Pr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-pr:bcc-a2)

Names (2): _corpus: _corpus:phase:la-pr:bcc-a2  
_tdb: _tdb:LaPr-21Su.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[LaPr-21Su.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaPr-21Su.tdb): BCC_A2, type code %B, sha256 `80dfa910cab65615…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : LA% PR% : VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2021.102285](https://doi.org/10.1016/j.calphad.2021.102285) D. Su, M.H. Rong, K.C. Yang, Q.R. Yao, J. Wang, G.H. Rao, H.Y. Zhou, Calphad, 74, 102285(2021)  
_assessment that models this phase_

## DHCP (La–Pr)

- Id: `phase:la-pr:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1068 K, x(Pr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-pr:dhcp-a3)

Names (2): _corpus: _corpus:phase:la-pr:dhcp-a3  
_tdb: _tdb:LaPr-21Su.tdb:DHCP  


### TDB models of DHCP (1): PHASE and CONSTITUENT statements as written

[LaPr-21Su.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaPr-21Su.tdb): DHCP, type code %A, sha256 `80dfa910cab65615…`

~~~~text
35: PHASE DHCP %A 1 1 !
36: CONST DHCP : LA% PR% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2021.102285](https://doi.org/10.1016/j.calphad.2021.102285) D. Su, M.H. Rong, K.C. Yang, Q.R. Yao, J. Wang, G.H. Rao, H.Y. Zhou, Calphad, 74, 102285(2021)  
_assessment that models this phase_

## FCC_A1 (La–Pr)

- Id: `phase:la-pr:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 549–1134 K, x(Pr) 0–0.52572
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-pr:fcc-a1)

Names (2): _corpus: _corpus:phase:la-pr:fcc-a1  
_tdb: _tdb:LaPr-21Su.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[LaPr-21Su.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaPr-21Su.tdb): FCC_A1, type code %A, sha256 `80dfa910cab65615…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : LA% PR : VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2021.102285](https://doi.org/10.1016/j.calphad.2021.102285) D. Su, M.H. Rong, K.C. Yang, Q.R. Yao, J. Wang, G.H. Rao, H.Y. Zhou, Calphad, 74, 102285(2021)  
_assessment that models this phase_

## LIQUID (La–Pr)

- Id: `phase:la-pr:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1193.03–2500 K, x(Pr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-pr:liquid)

Names (2): _corpus: _corpus:phase:la-pr:liquid  
_tdb: _tdb:LaPr-21Su.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[LaPr-21Su.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaPr-21Su.tdb): LIQUID, type code %, sha256 `80dfa910cab65615…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : LA PR : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.calphad.2021.102285](https://doi.org/10.1016/j.calphad.2021.102285) D. Su, M.H. Rong, K.C. Yang, Q.R. Yao, J. Wang, G.H. Rao, H.Y. Zhou, Calphad, 74, 102285(2021)  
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
