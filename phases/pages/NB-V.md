# Nb–V phases

> Nb–V system: 4 phases (tier A 3, liquid 1); 2 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/NB-V.html · Markdown: https://data.orchid-project.org/phases/pages/NB-V.md

4 phases (tier A 3, liquid 1); 2 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=NB-V) · [full JSON](https://data.orchid-project.org/phases/systems/NB-V.json) · [Nb–V system page](https://data.orchid-project.org/systems/NB-V.html) · [Markdown](https://data.orchid-project.org/phases/pages/NB-V.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Nb–V system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-nb-v-bcc-a2); _phase:nb-v:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–3999.25 K, x(V) 0–1 | 6 | 2 |
| [FCC_A1](#phase-nb-v-fcc-a1); _phase:nb-v:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [HCP_A3](#phase-nb-v-hcp-a3); _phase:nb-v:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [LIQUID](#phase-nb-v-liquid); _phase:nb-v:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 2130.84–4000 K, x(V) 0–1 | 0 | 2 |

## BCC_A2 (Nb–V)

- Id: `phase:nb-v:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–3999.25 K, x(V) 0–1
- Literature: 6 values (6 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nb-v:bcc-a2)

Names (5): _corpus: _corpus:phase:nb-v:bcc-a2  
_paper: _paper:10.1016/j.jallcom.2018.07.254:βNb, paper:10.1016/j.jallcom.2018.07.254:βV  
_tdb: _tdb:NbV-18Gao.tdb:BCC_A2, tdb:NbV-94Har-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[NbV-18Gao.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-18Gao.tdb): BCC_A2, type code %B, sha256 `f96fd20ab4c72185…`

~~~~text
34: PHASE BCC_A2 %B 2 1 3 !
35: CONST BCC_A2 : NB% V% : VA : !
~~~~

[NbV-94Har-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-94Har-LB.tdb): BCC_A2, type code %B, sha256 `ebe2e14dc51b70c6…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : NB% V% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jallcom.2018.07.254](https://doi.org/10.1016/j.jallcom.2018.07.254) Jiangtao Gao, Changrong Li, Jingbo Dang, Cuiping Guo, Zhenmin Du, Experimental determination and thermodynamic description of the Nb-V binary system, Journal of Alloys and Compounds 768, 316-322 (2018).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0364-5916(94)90008-6](https://doi.org/10.1016/0364-5916%2894%2990008-6) K.C. Hari Kumar, P. Wollants, L. Delaey, Calphad, 18, 71-79(1994).  
_assessment that models this phase_

## FCC_A1 (Nb–V)

- Id: `phase:nb-v:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nb-v:fcc-a1)

Names (3): _corpus: _corpus:phase:nb-v:fcc-a1  
_tdb: _tdb:NbV-18Gao.tdb:FCC_A1, tdb:NbV-94Har-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[NbV-18Gao.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-18Gao.tdb): FCC_A1, type code %A, sha256 `f96fd20ab4c72185…`

~~~~text
29: PHASE FCC_A1 %A 2 1 1 !
30: CONST FCC_A1 : NB V : VA : !
~~~~

[NbV-94Har-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-94Har-LB.tdb): FCC_A1, type code %A, sha256 `ebe2e14dc51b70c6…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : NB V : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0364-5916(94)90008-6](https://doi.org/10.1016/0364-5916%2894%2990008-6) K.C. Hari Kumar, P. Wollants, L. Delaey, Calphad, 18, 71-79(1994).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2018.07.254](https://doi.org/10.1016/j.jallcom.2018.07.254) Jiangtao Gao, Changrong Li, Jingbo Dang, Cuiping Guo, Zhenmin Du, Experimental determination and thermodynamic description of the Nb-V binary system, Journal of Alloys and Compounds 768, 316-322 (2018).  
_assessment that models this phase_

## HCP_A3 (Nb–V)

- Id: `phase:nb-v:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nb-v:hcp-a3)

Names (3): _corpus: _corpus:phase:nb-v:hcp-a3  
_tdb: _tdb:NbV-18Gao.tdb:HCP_A3, tdb:NbV-94Har-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[NbV-18Gao.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-18Gao.tdb): HCP_A3, type code %A, sha256 `f96fd20ab4c72185…`

~~~~text
39: PHASE HCP_A3 %A 2 1 0.5 !
40: CONST HCP_A3 : NB V : VA : !
~~~~

[NbV-94Har-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-94Har-LB.tdb): HCP_A3, type code %A, sha256 `ebe2e14dc51b70c6…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : NB V : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0364-5916(94)90008-6](https://doi.org/10.1016/0364-5916%2894%2990008-6) K.C. Hari Kumar, P. Wollants, L. Delaey, Calphad, 18, 71-79(1994).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2018.07.254](https://doi.org/10.1016/j.jallcom.2018.07.254) Jiangtao Gao, Changrong Li, Jingbo Dang, Cuiping Guo, Zhenmin Du, Experimental determination and thermodynamic description of the Nb-V binary system, Journal of Alloys and Compounds 768, 316-322 (2018).  
_assessment that models this phase_

## LIQUID (Nb–V)

- Id: `phase:nb-v:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 2130.84–4000 K, x(V) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:nb-v:liquid)

Names (3): _corpus: _corpus:phase:nb-v:liquid  
_tdb: _tdb:NbV-18Gao.tdb:LIQUID, tdb:NbV-94Har-LB.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[NbV-18Gao.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-18Gao.tdb): LIQUID, type code %, sha256 `f96fd20ab4c72185…`

~~~~text
24: PHASE LIQUID:L % 1 1 !
25: CONST LIQUID:L : NB V : !
~~~~

[NbV-94Har-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/NbV-94Har-LB.tdb): LIQUID, type code %, sha256 `ebe2e14dc51b70c6…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : NB V : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0364-5916(94)90008-6](https://doi.org/10.1016/0364-5916%2894%2990008-6) K.C. Hari Kumar, P. Wollants, L. Delaey, Calphad, 18, 71-79(1994).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2018.07.254](https://doi.org/10.1016/j.jallcom.2018.07.254) Jiangtao Gao, Changrong Li, Jingbo Dang, Cuiping Guo, Zhenmin Du, Experimental determination and thermodynamic description of the Nb-V binary system, Journal of Alloys and Compounds 768, 316-322 (2018).  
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
