# Cr–Ir phases

> Cr–Ir system: 5 phases (tier A 4, liquid 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/CR-IR.html · Markdown: https://data.orchid-project.org/phases/pages/CR-IR.md

5 phases (tier A 4, liquid 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=CR-IR) · [full JSON](https://data.orchid-project.org/phases/systems/CR-IR.json) · [Cr–Ir system page](https://data.orchid-project.org/systems/CR-IR.html) · [Markdown](https://data.orchid-project.org/phases/pages/CR-IR.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Cr–Ir system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-cr-ir-bcc-a2); _phase:cr-ir:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2180.98 K, x(Ir) 0–0.10881 | 2 | 1 |
| [CR3IR_A15](#phase-cr-ir-cr3ir-a15); _phase:cr-ir:cr3ir-a15_ | Cr3Si · A15 · cP8 · Pm-3n (223) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2013.31 K, x(Ir) 0.17169–0.27098 | 4 | 1 |
| [FCC_A1](#phase-cr-ir-fcc-a1); _phase:cr-ir:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2722.02 K, x(Ir) 0.71515–1 | 2 | 1 |
| [HCP_A3](#phase-cr-ir-hcp-a3); _phase:cr-ir:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–2475.91 K, x(Ir) 0.33375–0.67944 | 4 | 1 |
| [LIQUID](#phase-cr-ir-liquid); _phase:cr-ir:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1964.05–4000 K, x(Ir) 0–1 | 6 | 1 |

## BCC_A2 (Cr–Ir)

- Id: `phase:cr-ir:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2180.98 K, x(Ir) 0–0.10881
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cr-ir:bcc-a2)

Names (3): _corpus: _corpus:phase:cr-ir:bcc-a2  
_paper: _paper:10.1016/j.calphad.2008.12.009:(Cr)  
_tdb: _tdb:CrIr-09Zha.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[CrIr-09Zha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CrIr-09Zha.tdb): BCC_A2, type code %B, sha256 `98a0fa474a792ea5…`

~~~~text
35: PHASE BCC_A2 %B 2 1 3 !
36: CONST BCC_A2 : CR% IR : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2008.12.009](https://doi.org/10.1016/j.calphad.2008.12.009) C. Zhang, J. Zhu, D. Morgan, Y. Yang, F. Zhang, W.S. Cao et al., Thermodynamic modeling of the Cr–Ir binary system using the cluster/site approximation (CSA) coupling with first-principles energetic calculation, Calphad 33, 420-424 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0022-5088(73)90073-8](https://doi.org/10.1016/0022-5088%2873%2990073-8) R.M. Waterstrat, R.C. Manuszewski, The chromium-iridium constitution diagram, Journal of the Less Common Metals 32, 79-89 (1973).  
_cited as the source of values for this phase_

## CR3IR_A15 (Cr–Ir)

- Id: `phase:cr-ir:cr3ir-a15`; status `assigned`
- Structure: Cr3Si · A15 · cP8 · Pm-3n (223); type `st:a15-cr3si-cp8`; tier A: standard phase name; confidence high
- Caveat: partitioned order/disorder model in CrIr-09Zha.tdb also describes the disordered state
- Stability: stable in 1 of 1 calculated diagram(s): 300–2013.31 K, x(Ir) 0.17169–0.27098
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cr-ir:cr3ir-a15)

Names (3): _corpus: _corpus:phase:cr-ir:cr3ir-a15  
_paper: _paper:10.1016/j.calphad.2008.12.009:Cr3Ir  
_tdb: _tdb:CrIr-09Zha.tdb:CR3IR_A15  


### TDB models of CR3IR_A15 (1): PHASE and CONSTITUENT statements as written

[CrIr-09Zha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CrIr-09Zha.tdb): CR3IR_A15, type code %A, sha256 `98a0fa474a792ea5…`

~~~~text
45: PHASE CR3IR_A15 %A 2 3 1 !
46: CONST CR3IR_A15 : CR% IR : CR IR% : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2008.12.009](https://doi.org/10.1016/j.calphad.2008.12.009) C. Zhang, J. Zhu, D. Morgan, Y. Yang, F. Zhang, W.S. Cao et al., Thermodynamic modeling of the Cr–Ir binary system using the cluster/site approximation (CSA) coupling with first-principles energetic calculation, Calphad 33, 420-424 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0022-5088(73)90073-8](https://doi.org/10.1016/0022-5088%2873%2990073-8) R.M. Waterstrat, R.C. Manuszewski, The chromium-iridium constitution diagram, Journal of the Less Common Metals 32, 79-89 (1973).  
_cited as the source of values for this phase_

## FCC_A1 (Cr–Ir)

- Id: `phase:cr-ir:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2722.02 K, x(Ir) 0.71515–1
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cr-ir:fcc-a1)

Names (3): _corpus: _corpus:phase:cr-ir:fcc-a1  
_paper: _paper:10.1016/j.calphad.2008.12.009:(Ir)  
_tdb: _tdb:CrIr-09Zha.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[CrIr-09Zha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CrIr-09Zha.tdb): FCC_A1, type code %A, sha256 `98a0fa474a792ea5…`

~~~~text
30: PHASE FCC_A1 %A 2 1 1 !
31: CONST FCC_A1 : CR IR% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2008.12.009](https://doi.org/10.1016/j.calphad.2008.12.009) C. Zhang, J. Zhu, D. Morgan, Y. Yang, F. Zhang, W.S. Cao et al., Thermodynamic modeling of the Cr–Ir binary system using the cluster/site approximation (CSA) coupling with first-principles energetic calculation, Calphad 33, 420-424 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0022-5088(73)90073-8](https://doi.org/10.1016/0022-5088%2873%2990073-8) R.M. Waterstrat, R.C. Manuszewski, The chromium-iridium constitution diagram, Journal of the Less Common Metals 32, 79-89 (1973).  
_cited as the source of values for this phase_

## HCP_A3 (Cr–Ir)

- Id: `phase:cr-ir:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2475.91 K, x(Ir) 0.33375–0.67944
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cr-ir:hcp-a3)

Names (4): _corpus: _corpus:phase:cr-ir:hcp-a3  
_paper: _paper:10.1016/j.calphad.2008.12.009:ε  
_system_alias: _system_alias:cr-ir:epsilon  
_tdb: _tdb:CrIr-09Zha.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[CrIr-09Zha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CrIr-09Zha.tdb): HCP_A3, type code %A, sha256 `98a0fa474a792ea5…`

~~~~text
40: PHASE HCP_A3 %A 2 1 0.5 !
41: CONST HCP_A3 : CR IR : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2008.12.009](https://doi.org/10.1016/j.calphad.2008.12.009) C. Zhang, J. Zhu, D. Morgan, Y. Yang, F. Zhang, W.S. Cao et al., Thermodynamic modeling of the Cr–Ir binary system using the cluster/site approximation (CSA) coupling with first-principles energetic calculation, Calphad 33, 420-424 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0022-5088(73)90073-8](https://doi.org/10.1016/0022-5088%2873%2990073-8) R.M. Waterstrat, R.C. Manuszewski, The chromium-iridium constitution diagram, Journal of the Less Common Metals 32, 79-89 (1973).  
_cited as the source of values for this phase_

## LIQUID (Cr–Ir)

- Id: `phase:cr-ir:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1964.05–4000 K, x(Ir) 0–1
- Literature: 6 values (6 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cr-ir:liquid)

Names (3): _corpus: _corpus:phase:cr-ir:liquid  
_paper: _paper:10.1016/j.calphad.2008.12.009:Liquid  
_tdb: _tdb:CrIr-09Zha.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[CrIr-09Zha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CrIr-09Zha.tdb): LIQUID, type code %, sha256 `98a0fa474a792ea5…`

~~~~text
25: PHASE LIQUID:L % 1 1 !
26: CONST LIQUID:L : CR IR : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2008.12.009](https://doi.org/10.1016/j.calphad.2008.12.009) C. Zhang, J. Zhu, D. Morgan, Y. Yang, F. Zhang, W.S. Cao et al., Thermodynamic modeling of the Cr–Ir binary system using the cluster/site approximation (CSA) coupling with first-principles energetic calculation, Calphad 33, 420-424 (2009).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0022-5088(73)90073-8](https://doi.org/10.1016/0022-5088%2873%2990073-8) R.M. Waterstrat, R.C. Manuszewski, The chromium-iridium constitution diagram, Journal of the Less Common Metals 32, 79-89 (1973).  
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
