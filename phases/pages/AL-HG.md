# Al–Hg phases

> Al–Hg system: 5 phases (tier A 4, liquid 1); 2 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/AL-HG.html · Markdown: https://data.orchid-project.org/phases/pages/AL-HG.md

5 phases (tier A 4, liquid 1); 2 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=AL-HG) · [full JSON](https://data.orchid-project.org/phases/systems/AL-HG.json) · [Al–Hg system page](https://data.orchid-project.org/systems/AL-HG.html) · [Markdown](https://data.orchid-project.org/phases/pages/AL-HG.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Al–Hg system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [RHOMBO_A10](#phase-al-hg-a10-rhombo); _phase:al-hg:a10-rhombo_ | alpha-Hg · A10 · hR1 · R-3m (166) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [BCC_A2](#phase-al-hg-bcc-a2); _phase:al-hg:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-al-hg-fcc-a1); _phase:al-hg:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–937.04 K, x(Hg) 0–0.00402 | 0 | 1 |
| [HCP_A3](#phase-al-hg-hcp-a3); _phase:al-hg:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-al-hg-liquid); _phase:al-hg:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(Hg) 0–1 | 42 | 1 |

## RHOMBO_A10 (Al–Hg)

- Id: `phase:al-hg:a10-rhombo`; status `assigned`
- Structure: alpha-Hg · A10 · hR1 · R-3m (166); type `st:a10-alpha-hg-hr1`; tier A: standard phase name; confidence high
- Stoichiometry: Hg 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:al-hg:a10-rhombo)

Names (2): _corpus: _corpus:phase:al-hg:a10-rhombo  
_tdb: _tdb:AlHg-85McA.tdb:RHOMBO_A10  


### TDB models of RHOMBO_A10 (1): PHASE and CONSTITUENT statements as written

[AlHg-85McA.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AlHg-85McA.tdb): RHOMBO_A10, type code %, sha256 `3d4950673c0b71f5…`

~~~~text
43: PHASE RHOMBO_A10 % 1 1 !
44: CONST RHOMBO_A10 : HG : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02880401](https://doi.org/10.1007/BF02880401) A.J. McAlister, Bull. Alloy Phase Diag., 6, 219-22(1985).  
_assessment that models this phase_

## BCC_A2 (Al–Hg)

- Id: `phase:al-hg:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stoichiometry: Al 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:al-hg:bcc-a2)

Names (2): _corpus: _corpus:phase:al-hg:bcc-a2  
_tdb: _tdb:AlHg-85McA.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[AlHg-85McA.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AlHg-85McA.tdb): BCC_A2, type code %B, sha256 `3d4950673c0b71f5…`

~~~~text
33: PHASE BCC_A2 %B 2 1 3 !
34: CONST BCC_A2 : AL : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02880401](https://doi.org/10.1007/BF02880401) A.J. McAlister, Bull. Alloy Phase Diag., 6, 219-22(1985).  
_assessment that models this phase_

## FCC_A1 (Al–Hg)

- Id: `phase:al-hg:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–937.04 K, x(Hg) 0–0.00402
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:al-hg:fcc-a1)

Names (2): _corpus: _corpus:phase:al-hg:fcc-a1  
_tdb: _tdb:AlHg-85McA.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[AlHg-85McA.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AlHg-85McA.tdb): FCC_A1, type code %A, sha256 `3d4950673c0b71f5…`

~~~~text
28: PHASE FCC_A1 %A 2 1 1 !
29: CONST FCC_A1 : AL% HG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02880401](https://doi.org/10.1007/BF02880401) A.J. McAlister, Bull. Alloy Phase Diag., 6, 219-22(1985).  
_assessment that models this phase_

## HCP_A3 (Al–Hg)

- Id: `phase:al-hg:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:al-hg:hcp-a3)

Names (2): _corpus: _corpus:phase:al-hg:hcp-a3  
_tdb: _tdb:AlHg-85McA.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[AlHg-85McA.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AlHg-85McA.tdb): HCP_A3, type code %A, sha256 `3d4950673c0b71f5…`

~~~~text
38: PHASE HCP_A3 %A 2 1 0.5 !
39: CONST HCP_A3 : AL HG : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02880401](https://doi.org/10.1007/BF02880401) A.J. McAlister, Bull. Alloy Phase Diag., 6, 219-22(1985).  
_assessment that models this phase_

## LIQUID (Al–Hg)

- Id: `phase:al-hg:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(Hg) 0–1
- Literature: 42 values (42 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:al-hg:liquid)

Names (3): _corpus: _corpus:phase:al-hg:liquid  
_paper: _paper:10.1007/bf02880401:liquid  
_tdb: _tdb:AlHg-85McA.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[AlHg-85McA.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AlHg-85McA.tdb): LIQUID, type code %, sha256 `3d4950673c0b71f5…`

~~~~text
23: PHASE LIQUID:L % 1 1 !
24: CONST LIQUID:L : AL HG : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1007/BF02880401](https://doi.org/10.1007/BF02880401) A.J. McAlister, Bull. Alloy Phase Diag., 6, 219-22(1985).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1002/zaac.19402450307](https://doi.org/10.1002/zaac.19402450307) Wilhelm Klemm, Paul Weiss, Notiz über die Löslichkeit von Aluminium in Quecksilber, Z. Anorg. Allg. Chem. 245, 285-287 (1940).  
_cited as the source of values for this phase_
- [doi:10.1021/ja01172a092](https://doi.org/10.1021/ja01172a092) Herman A. Liebhafsky, The Liquidus Curve for Aluminum in Mercury, J. Am. Chem. Soc. 71, 1468-1470 (1949).  
_cited as the source of values for this phase_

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
