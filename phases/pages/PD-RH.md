# Pd–Rh phases

> Pd–Rh system: 4 phases (tier A 3, liquid 1); 2 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/PD-RH.html · Markdown: https://data.orchid-project.org/phases/pages/PD-RH.md

4 phases (tier A 3, liquid 1); 2 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=PD-RH) · [full JSON](https://data.orchid-project.org/phases/systems/PD-RH.json) · [Pd–Rh system page](https://data.orchid-project.org/systems/PD-RH.html) · [Markdown](https://data.orchid-project.org/phases/pages/PD-RH.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Pd–Rh system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-pd-rh-bcc-a2); _phase:pd-rh:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 3 calculated diagram(s) | 0 | 3 |
| [FCC_A1](#phase-pd-rh-fcc-a1); _phase:pd-rh:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 300–3072 K, x(Rh) 0–1 | 0 | 3 |
| [HCP_A3](#phase-pd-rh-hcp-a3); _phase:pd-rh:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 3 calculated diagram(s) | 0 | 3 |
| [LIQUID](#phase-pd-rh-liquid); _phase:pd-rh:liquid_ | liquid | liquid | stable in 3 of 3 calculated diagram(s): 1828–4000 K, x(Rh) 0–1 | 0 | 3 |

## BCC_A2 (Pd–Rh)

- Id: `phase:pd-rh:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 3 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:pd-rh:bcc-a2)

Names (4): _corpus: _corpus:phase:pd-rh:bcc-a2  
_tdb: _tdb:PdRh-04Kor-LB.tdb:BCC_A2, tdb:PdRh-16Gos.tdb:BCC_A2, tdb:PdRh-22Lau.tdb:BCC_A2  


### TDB models of BCC_A2 (3): PHASE and CONSTITUENT statements as written

[PdRh-04Kor-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-04Kor-LB.tdb): BCC_A2, type code %B, sha256 `236e300bbb2d33e3…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : PD RH : VA : !
~~~~

[PdRh-16Gos.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-16Gos.tdb): BCC_A2, type code %B, sha256 `e23fb73960334343…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : PD RH : VA : !
~~~~

[PdRh-22Lau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-22Lau.tdb): BCC_A2, type code %B, sha256 `fab4e8c17fea05f7…`

~~~~text
32: PHASE BCC_A2 %B 2 1 3 !
33: CONST BCC_A2 : PD RH : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jct.2022.106831](https://doi.org/10.1016/j.jct.2022.106831) C. Laurin, A. Quaini, E. Regnier, A. Laplace, T. Croze, S. Gossé, The metallic palladium-rhodium solution in interaction with oxygen: The Pd-Rh-O phase diagram and thermodynamics, The Journal of Chemical Thermodynamics 172, 106831 (2022).  
_assessment that models this phase_
- [doi:10.1016/j.jnucmat.2016.03.025](https://doi.org/10.1016/j.jnucmat.2016.03.025) S. Gossé, N. Dupin, C. Guéneau, J.-C. Crivello, J.-M. Joubert, Thermodynamic assessment of the Pd Rh Ru system using calphad and first-principles methods, Journal of Nuclear Materials 474, 163-173 (2016).  
_assessment that models this phase_

## FCC_A1 (Pd–Rh)

- Id: `phase:pd-rh:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 300–3072 K, x(Rh) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:pd-rh:fcc-a1)

Names (4): _corpus: _corpus:phase:pd-rh:fcc-a1  
_tdb: _tdb:PdRh-04Kor-LB.tdb:FCC_A1, tdb:PdRh-16Gos.tdb:FCC_A1, tdb:PdRh-22Lau.tdb:FCC_A1  


### TDB models of FCC_A1 (3): PHASE and CONSTITUENT statements as written

[PdRh-04Kor-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-04Kor-LB.tdb): FCC_A1, type code %A, sha256 `236e300bbb2d33e3…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : PD RH : VA : !
~~~~

[PdRh-16Gos.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-16Gos.tdb): FCC_A1, type code %A, sha256 `e23fb73960334343…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : PD RH : VA : !
~~~~

[PdRh-22Lau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-22Lau.tdb): FCC_A1, type code %A, sha256 `fab4e8c17fea05f7…`

~~~~text
27: PHASE FCC_A1 %A 2 1 1 !
28: CONST FCC_A1 : PD RH : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jct.2022.106831](https://doi.org/10.1016/j.jct.2022.106831) C. Laurin, A. Quaini, E. Regnier, A. Laplace, T. Croze, S. Gossé, The metallic palladium-rhodium solution in interaction with oxygen: The Pd-Rh-O phase diagram and thermodynamics, The Journal of Chemical Thermodynamics 172, 106831 (2022).  
_assessment that models this phase_
- [doi:10.1016/j.jnucmat.2016.03.025](https://doi.org/10.1016/j.jnucmat.2016.03.025) S. Gossé, N. Dupin, C. Guéneau, J.-C. Crivello, J.-M. Joubert, Thermodynamic assessment of the Pd Rh Ru system using calphad and first-principles methods, Journal of Nuclear Materials 474, 163-173 (2016).  
_assessment that models this phase_

## HCP_A3 (Pd–Rh)

- Id: `phase:pd-rh:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 3 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:pd-rh:hcp-a3)

Names (4): _corpus: _corpus:phase:pd-rh:hcp-a3  
_tdb: _tdb:PdRh-04Kor-LB.tdb:HCP_A3, tdb:PdRh-16Gos.tdb:HCP_A3, tdb:PdRh-22Lau.tdb:HCP_A3  


### TDB models of HCP_A3 (3): PHASE and CONSTITUENT statements as written

[PdRh-04Kor-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-04Kor-LB.tdb): HCP_A3, type code %A, sha256 `236e300bbb2d33e3…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : PD RH : VA : !
~~~~

[PdRh-16Gos.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-16Gos.tdb): HCP_A3, type code %A, sha256 `e23fb73960334343…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : PD RH : VA : !
~~~~

[PdRh-22Lau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-22Lau.tdb): HCP_A3, type code %A, sha256 `fab4e8c17fea05f7…`

~~~~text
37: PHASE HCP_A3 %A 2 1 0.5 !
38: CONST HCP_A3 : PD RH : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jct.2022.106831](https://doi.org/10.1016/j.jct.2022.106831) C. Laurin, A. Quaini, E. Regnier, A. Laplace, T. Croze, S. Gossé, The metallic palladium-rhodium solution in interaction with oxygen: The Pd-Rh-O phase diagram and thermodynamics, The Journal of Chemical Thermodynamics 172, 106831 (2022).  
_assessment that models this phase_
- [doi:10.1016/j.jnucmat.2016.03.025](https://doi.org/10.1016/j.jnucmat.2016.03.025) S. Gossé, N. Dupin, C. Guéneau, J.-C. Crivello, J.-M. Joubert, Thermodynamic assessment of the Pd Rh Ru system using calphad and first-principles methods, Journal of Nuclear Materials 474, 163-173 (2016).  
_assessment that models this phase_

## LIQUID (Pd–Rh)

- Id: `phase:pd-rh:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 1828–4000 K, x(Rh) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:pd-rh:liquid)

Names (4): _corpus: _corpus:phase:pd-rh:liquid  
_tdb: _tdb:PdRh-04Kor-LB.tdb:LIQUID, tdb:PdRh-16Gos.tdb:LIQUID, tdb:PdRh-22Lau.tdb:LIQUID  


### TDB models of LIQUID (3): PHASE and CONSTITUENT statements as written

[PdRh-04Kor-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-04Kor-LB.tdb): LIQUID, type code %, sha256 `236e300bbb2d33e3…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : PD RH : !
~~~~

[PdRh-16Gos.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-16Gos.tdb): LIQUID, type code %, sha256 `e23fb73960334343…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : PD RH : !
~~~~

[PdRh-22Lau.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/PdRh-22Lau.tdb): LIQUID, type code %, sha256 `fab4e8c17fea05f7…`

~~~~text
22: PHASE LIQUID:L % 1 1 !
23: CONST LIQUID:L : PD RH : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.jct.2022.106831](https://doi.org/10.1016/j.jct.2022.106831) C. Laurin, A. Quaini, E. Regnier, A. Laplace, T. Croze, S. Gossé, The metallic palladium-rhodium solution in interaction with oxygen: The Pd-Rh-O phase diagram and thermodynamics, The Journal of Chemical Thermodynamics 172, 106831 (2022).  
_assessment that models this phase_
- [doi:10.1016/j.jnucmat.2016.03.025](https://doi.org/10.1016/j.jnucmat.2016.03.025) S. Gossé, N. Dupin, C. Guéneau, J.-C. Crivello, J.-M. Joubert, Thermodynamic assessment of the Pd Rh Ru system using calphad and first-principles methods, Journal of Nuclear Materials 474, 163-173 (2016).  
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
