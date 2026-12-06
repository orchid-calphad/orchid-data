# Li–Mg phases

> Li–Mg system: 4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/LI-MG.html · Markdown: https://data.orchid-project.org/phases/pages/LI-MG.md

4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=LI-MG) · [full JSON](https://data.orchid-project.org/phases/systems/LI-MG.json) · [Li–Mg system page](https://data.orchid-project.org/systems/LI-MG.html) · [Markdown](https://data.orchid-project.org/phases/pages/LI-MG.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Li–Mg system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-li-mg-bcc-a2); _phase:li-mg:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 300–867.42 K, x(Mg) 0–0.76028 | 0 | 3 |
| [FCC_A1](#phase-li-mg-fcc-a1); _phase:li-mg:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 3 calculated diagram(s) | 0 | 3 |
| [HCP_A3](#phase-li-mg-hcp-a3); _phase:li-mg:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 300–923 K, x(Mg) 0.81069–1 | 0 | 3 |
| [LIQUID](#phase-li-mg-liquid); _phase:li-mg:liquid_ | liquid | liquid | stable in 3 of 3 calculated diagram(s): 450.47–2500 K, x(Mg) 0–1 | 1 | 3 |

## BCC_A2 (Li–Mg)

- Id: `phase:li-mg:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 300–867.42 K, x(Mg) 0–0.76028
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:li-mg:bcc-a2)

Names (4): _corpus: _corpus:phase:li-mg:bcc-a2  
_tdb: _tdb:LiMg-00Bra.tdb:BCC_A2, tdb:LiMg-11Wan.tdb:BCC_A2, tdb:LiMg-90Sau-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (3): PHASE and CONSTITUENT statements as written

[LiMg-00Bra.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-00Bra.tdb): BCC_A2, type code %B, sha256 `0c400e6056a51a6b…`

~~~~text
35: PHASE BCC_A2 %B 2 1 3 !
36: CONST BCC_A2 : LI% MG : VA : !
~~~~

[LiMg-11Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-11Wan.tdb): BCC_A2, type code %B, sha256 `7acf87c1787c5e80…`

~~~~text
29: PHASE BCC_A2 %B 2 1 3 !
30: CONST BCC_A2 : LI% MG : VA : !
~~~~

[LiMg-90Sau-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-90Sau-LB.tdb): BCC_A2, type code %, sha256 `ad16964d3d8f07a5…`

~~~~text
40: PHASE BCC_A2 % 2 1 3 !
41: CONST BCC_A2 : LI% MG : VA : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/0364-5916(90)90040-7](https://doi.org/10.1016/0364-5916%2890%2990040-7) N. Saunders, Calphad, 14, 61-70 (1990).  
_assessment that models this phase_
- [doi:10.1016/j.calphad.2011.09.003](https://doi.org/10.1016/j.calphad.2011.09.003) Peisheng Wang, Yong Du, Shuhong Liu, Thermodynamic optimization of the Li–Mg and Al–Li–Mg systems, Calphad 35, 523-532 (2011).  
_assessment that models this phase_
- [doi:10.1016/S0040-6031(99)00325-1](https://doi.org/10.1016/S0040-6031%2899%2900325-1) M.H. Braga, L.F. Malheiros, M. Hamalainen, Thermochim. Acta, 344, 47-54(2000).  
_assessment that models this phase_

## FCC_A1 (Li–Mg)

- Id: `phase:li-mg:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 3 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:li-mg:fcc-a1)

Names (4): _corpus: _corpus:phase:li-mg:fcc-a1  
_tdb: _tdb:LiMg-00Bra.tdb:FCC_A1, tdb:LiMg-11Wan.tdb:FCC_A1, tdb:LiMg-90Sau-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (3): PHASE and CONSTITUENT statements as written

[LiMg-00Bra.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-00Bra.tdb): FCC_A1, type code %A, sha256 `0c400e6056a51a6b…`

~~~~text
30: PHASE FCC_A1 %A 2 1 1 !
31: CONST FCC_A1 : LI MG : VA : !
~~~~

[LiMg-11Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-11Wan.tdb): FCC_A1, type code %A, sha256 `7acf87c1787c5e80…`

~~~~text
24: PHASE FCC_A1 %A 2 1 1 !
25: CONST FCC_A1 : LI MG : VA : !
~~~~

[LiMg-90Sau-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-90Sau-LB.tdb): FCC_A1, type code %, sha256 `ad16964d3d8f07a5…`

~~~~text
35: PHASE FCC_A1 % 2 1 1 !
36: CONST FCC_A1 : LI MG : VA : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/0364-5916(90)90040-7](https://doi.org/10.1016/0364-5916%2890%2990040-7) N. Saunders, Calphad, 14, 61-70 (1990).  
_assessment that models this phase_
- [doi:10.1016/j.calphad.2011.09.003](https://doi.org/10.1016/j.calphad.2011.09.003) Peisheng Wang, Yong Du, Shuhong Liu, Thermodynamic optimization of the Li–Mg and Al–Li–Mg systems, Calphad 35, 523-532 (2011).  
_assessment that models this phase_
- [doi:10.1016/S0040-6031(99)00325-1](https://doi.org/10.1016/S0040-6031%2899%2900325-1) M.H. Braga, L.F. Malheiros, M. Hamalainen, Thermochim. Acta, 344, 47-54(2000).  
_assessment that models this phase_

## HCP_A3 (Li–Mg)

- Id: `phase:li-mg:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 300–923 K, x(Mg) 0.81069–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:li-mg:hcp-a3)

Names (4): _corpus: _corpus:phase:li-mg:hcp-a3  
_tdb: _tdb:LiMg-00Bra.tdb:HCP_A3, tdb:LiMg-11Wan.tdb:HCP_A3, tdb:LiMg-90Sau-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (3): PHASE and CONSTITUENT statements as written

[LiMg-00Bra.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-00Bra.tdb): HCP_A3, type code %A, sha256 `0c400e6056a51a6b…`

~~~~text
40: PHASE HCP_A3 %A 2 1 0.5 !
41: CONST HCP_A3 : LI MG% : VA: !
~~~~

[LiMg-11Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-11Wan.tdb): HCP_A3, type code %A, sha256 `7acf87c1787c5e80…`

~~~~text
34: PHASE HCP_A3 %A 2 1 0.5 !
35: CONST HCP_A3 : LI MG% : VA: !
~~~~

[LiMg-90Sau-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-90Sau-LB.tdb): HCP_A3, type code %, sha256 `ad16964d3d8f07a5…`

~~~~text
45: PHASE HCP_A3 % 2 1 0.5 !
46: CONST HCP_A3 : LI MG% : VA: !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/0364-5916(90)90040-7](https://doi.org/10.1016/0364-5916%2890%2990040-7) N. Saunders, Calphad, 14, 61-70 (1990).  
_assessment that models this phase_
- [doi:10.1016/j.calphad.2011.09.003](https://doi.org/10.1016/j.calphad.2011.09.003) Peisheng Wang, Yong Du, Shuhong Liu, Thermodynamic optimization of the Li–Mg and Al–Li–Mg systems, Calphad 35, 523-532 (2011).  
_assessment that models this phase_
- [doi:10.1016/S0040-6031(99)00325-1](https://doi.org/10.1016/S0040-6031%2899%2900325-1) M.H. Braga, L.F. Malheiros, M. Hamalainen, Thermochim. Acta, 344, 47-54(2000).  
_assessment that models this phase_

## LIQUID (Li–Mg)

- Id: `phase:li-mg:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 450.47–2500 K, x(Mg) 0–1
- Literature: 1 values (1 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:li-mg:liquid)

Names (5): _corpus: _corpus:phase:li-mg:liquid  
_paper: _paper:sha256-85fd53a1a176b694:L  
_tdb: _tdb:LiMg-00Bra.tdb:LIQUID, tdb:LiMg-11Wan.tdb:LIQUID, tdb:LiMg-90Sau-LB.tdb:LIQUID  


### TDB models of LIQUID (3): PHASE and CONSTITUENT statements as written

[LiMg-00Bra.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-00Bra.tdb): LIQUID, type code %, sha256 `0c400e6056a51a6b…`

~~~~text
25: PHASE LIQUID:L % 1 1 !
26: CONST LIQUID:L : LI MG : !
~~~~

[LiMg-11Wan.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-11Wan.tdb): LIQUID, type code %, sha256 `7acf87c1787c5e80…`

~~~~text
19: PHASE LIQUID:L % 1 1 !
20: CONST LIQUID:L : LI MG : !
~~~~

[LiMg-90Sau-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LiMg-90Sau-LB.tdb): LIQUID, type code %, sha256 `ad16964d3d8f07a5…`

~~~~text
30: PHASE LIQUID:L % 1 1 !
31: CONST LIQUID:L : LI MG : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1016/0364-5916(90)90040-7](https://doi.org/10.1016/0364-5916%2890%2990040-7) N. Saunders, Calphad, 14, 61-70 (1990).  
_assessment that models this phase_
- [doi:10.1016/j.calphad.2011.09.003](https://doi.org/10.1016/j.calphad.2011.09.003) Peisheng Wang, Yong Du, Shuhong Liu, Thermodynamic optimization of the Li–Mg and Al–Li–Mg systems, Calphad 35, 523-532 (2011).  
_assessment that models this phase_
- [doi:10.1016/S0040-6031(99)00325-1](https://doi.org/10.1016/S0040-6031%2899%2900325-1) M.H. Braga, L.F. Malheiros, M. Hamalainen, Thermochim. Acta, 344, 47-54(2000).  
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
