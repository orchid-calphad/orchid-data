# La–V phases

> La–V system: 5 phases (tier A 4, liquid 1); 4 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/LA-V.html · Markdown: https://data.orchid-project.org/phases/pages/LA-V.md

5 phases (tier A 4, liquid 1); 4 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=LA-V) · [full JSON](https://data.orchid-project.org/phases/systems/LA-V.json) · [La–V system page](https://data.orchid-project.org/systems/LA-V.html) · [Markdown](https://data.orchid-project.org/phases/pages/LA-V.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the La–V system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-la-v-bcc-a2); _phase:la-v:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–3999.22 K, x(V) 0–1 | 13 | 1 |
| [DHCP](#phase-la-v-dhcp-a3); _phase:la-v:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–644.99 K, x(V) 0–0 | 4 | 1 |
| [FCC_A1](#phase-la-v-fcc-a1); _phase:la-v:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 549.99–1188.5 K, x(V) 0–0.001 | 6 | 1 |
| [HCP_A3](#phase-la-v-hcp-a3); _phase:la-v:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-la-v-liquid); _phase:la-v:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1193.73–4000 K, x(V) 0–1 | 8 | 1 |

## BCC_A2 (La–V)

- Id: `phase:la-v:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–3999.22 K, x(V) 0–1
- Literature: 13 values (13 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-v:bcc-a2)

Names (4): _corpus: _corpus:phase:la-v:bcc-a2  
_paper: _paper:10.1007/s11669-010-9779-4:V, paper:10.1007/s11669-010-9779-4:γLa  
_tdb: _tdb:LaV-10Cha.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[LaV-10Cha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaV-10Cha.tdb): BCC_A2, type code %B, sha256 `4fc8846a0608c358…`

~~~~text
31: PHASE BCC_A2 %B 2 1 3 !
32: CONST BCC_A2 : LA% V% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1007/s11669-010-9779-4](https://doi.org/10.1007/s11669-010-9779-4) Wren Chan, Michael C. Gao, Ömer N. Doğan, Paul King, Thermodynamic Assessment of V-Rare Earth Systems, J. Phase Equilib. Diffus. 31, 425-432 (2010).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0364-5916(88)90033-8](https://doi.org/10.1016/0364-5916%2888%2990033-8) J.F. Smith, K.J. Lee, and D.M. Martin, Binary Rare EarthVanadium Systems, CALPHAD, 1988, 12, p 89-96  
_cited as the source of values for this phase_

## DHCP (La–V)

- Id: `phase:la-v:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stoichiometry: La 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–644.99 K, x(V) 0–0
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-v:dhcp-a3)

Names (4): _corpus: _corpus:phase:la-v:dhcp-a3, corpus:phase:la-v:dhcp  
_paper: _paper:10.1007/s11669-010-9779-4:αLa  
_tdb: _tdb:LaV-10Cha.tdb:DHCP  


### TDB models of DHCP (1): PHASE and CONSTITUENT statements as written

[LaV-10Cha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaV-10Cha.tdb): DHCP, type code %, sha256 `4fc8846a0608c358…`

~~~~text
41: PHASE DHCP % 1 1 !
42: CONST DHCP : LA : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1007/s11669-010-9779-4](https://doi.org/10.1007/s11669-010-9779-4) Wren Chan, Michael C. Gao, Ömer N. Doğan, Paul King, Thermodynamic Assessment of V-Rare Earth Systems, J. Phase Equilib. Diffus. 31, 425-432 (2010).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0364-5916(88)90033-8](https://doi.org/10.1016/0364-5916%2888%2990033-8) J.F. Smith, K.J. Lee, and D.M. Martin, Binary Rare EarthVanadium Systems, CALPHAD, 1988, 12, p 89-96  
_cited as the source of values for this phase_
- [doi:10.1016/0364-5916(91)90030-n](https://doi.org/10.1016/0364-5916%2891%2990030-n) A.T. Dinsdale, SGTE data for pure elements, Calphad 15, 317-425 (1991).  
_cited as the source of values for this phase_

## FCC_A1 (La–V)

- Id: `phase:la-v:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 549.99–1188.5 K, x(V) 0–0.001
- Literature: 6 values (6 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-v:fcc-a1)

Names (3): _corpus: _corpus:phase:la-v:fcc-a1  
_paper: _paper:10.1007/s11669-010-9779-4:βLa  
_tdb: _tdb:LaV-10Cha.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[LaV-10Cha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaV-10Cha.tdb): FCC_A1, type code %A, sha256 `4fc8846a0608c358…`

~~~~text
26: PHASE FCC_A1 %A 2 1 1 !
27: CONST FCC_A1 : LA% V : VA : !
~~~~

Example references (3 of 3; assessments first): 

- [doi:10.1007/s11669-010-9779-4](https://doi.org/10.1007/s11669-010-9779-4) Wren Chan, Michael C. Gao, Ömer N. Doğan, Paul King, Thermodynamic Assessment of V-Rare Earth Systems, J. Phase Equilib. Diffus. 31, 425-432 (2010).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0364-5916(88)90033-8](https://doi.org/10.1016/0364-5916%2888%2990033-8) J.F. Smith, K.J. Lee, and D.M. Martin, Binary Rare EarthVanadium Systems, CALPHAD, 1988, 12, p 89-96  
_cited as the source of values for this phase_
- [doi:10.1016/0364-5916(91)90030-n](https://doi.org/10.1016/0364-5916%2891%2990030-n) A.T. Dinsdale, SGTE data for pure elements, Calphad 15, 317-425 (1991).  
_cited as the source of values for this phase_

## HCP_A3 (La–V)

- Id: `phase:la-v:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stoichiometry: V 1.0000
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-v:hcp-a3)

Names (2): _corpus: _corpus:phase:la-v:hcp-a3  
_tdb: _tdb:LaV-10Cha.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[LaV-10Cha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaV-10Cha.tdb): HCP_A3, type code %A, sha256 `4fc8846a0608c358…`

~~~~text
36: PHASE HCP_A3 %A 2 1 0.5 !
37: CONST HCP_A3 : V : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9779-4](https://doi.org/10.1007/s11669-010-9779-4) Wren Chan, Michael C. Gao, Ömer N. Doğan, Paul King, Thermodynamic Assessment of V-Rare Earth Systems, J. Phase Equilib. Diffus. 31, 425-432 (2010).  
_assessment that models this phase_

## LIQUID (La–V)

- Id: `phase:la-v:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1193.73–4000 K, x(V) 0–1
- Literature: 8 values (8 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-v:liquid)

Names (5): _corpus: _corpus:phase:la-v:liquid  
_paper: _paper:10.1007/s11669-010-9779-4:L, paper:10.1007/s11669-010-9779-4:L1, paper:10.1007/s11669-010-9779-4:L2  
_tdb: _tdb:LaV-10Cha.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[LaV-10Cha.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaV-10Cha.tdb): LIQUID, type code %, sha256 `4fc8846a0608c358…`

~~~~text
21: PHASE LIQUID:L % 1 1 !
22: CONST LIQUID:L : LA V : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1007/s11669-010-9779-4](https://doi.org/10.1007/s11669-010-9779-4) Wren Chan, Michael C. Gao, Ömer N. Doğan, Paul King, Thermodynamic Assessment of V-Rare Earth Systems, J. Phase Equilib. Diffus. 31, 425-432 (2010).  
_assessment that models this phase; reports values for this phase_
- [doi:10.1016/0364-5916(88)90033-8](https://doi.org/10.1016/0364-5916%2888%2990033-8) J.F. Smith, K.J. Lee, and D.M. Martin, Binary Rare EarthVanadium Systems, CALPHAD, 1988, 12, p 89-96  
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
