# Mn–Sr phases

> Mn–Sr system: 6 phases (tier A 5, liquid 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/MN-SR.html · Markdown: https://data.orchid-project.org/phases/pages/MN-SR.md

6 phases (tier A 5, liquid 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=MN-SR) · [full JSON](https://data.orchid-project.org/phases/systems/MN-SR.json) · [Mn–Sr system page](https://data.orchid-project.org/systems/MN-SR.html) · [Markdown](https://data.orchid-project.org/phases/pages/MN-SR.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Mn–Sr system (6)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-mn-sr-bcc-a2); _phase:mn-sr:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300.64–2500 K, x(Sr) 0–1 | 0 | 1 |
| [CBCC_A12](#phase-mn-sr-cbcc-a12); _phase:mn-sr:cbcc-a12_ | alpha-Mn · A12 · cI58 · I-43m (217) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–980 K, x(Sr) 0–0 | 0 | 1 |
| [CUB_A13](#phase-mn-sr-cub-a13); _phase:mn-sr:cub-a13_ | beta-Mn · A13 · cP20 · P4_132 (213) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 980–1470.4 K, x(Sr) 0–0 | 0 | 1 |
| [FCC_A1](#phase-mn-sr-fcc-a1); _phase:mn-sr:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1470.4 K, x(Sr) 0–1 | 0 | 1 |
| [HCP_A3](#phase-mn-sr-hcp-a3); _phase:mn-sr:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-mn-sr-liquid); _phase:mn-sr:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1045.34–2500 K, x(Sr) 0–1 | 0 | 1 |

## BCC_A2 (Mn–Sr)

- Id: `phase:mn-sr:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300.64–2500 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:bcc-a2)

Names (2): _corpus: _corpus:phase:mn-sr:bcc-a2  
_tdb: _tdb:MnSr-11Pen.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): BCC_A2, type code %B, sha256 `982430fc7010b89e…`

~~~~text
37: PHASE BCC_A2 %B 2 1 3 !
38: CONST BCC_A2 : MN% SR% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
_assessment that models this phase_

## CBCC_A12 (Mn–Sr)

- Id: `phase:mn-sr:cbcc-a12`; status `assigned`
- Structure: alpha-Mn · A12 · cI58 · I-43m (217); type `st:a12-alpha-mn-ci58`; tier A: standard phase name; confidence high
- Stoichiometry: Mn 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–980 K, x(Sr) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:cbcc-a12)

Names (2): _corpus: _corpus:phase:mn-sr:cbcc-a12  
_tdb: _tdb:MnSr-11Pen.tdb:CBCC_A12  


### TDB models of CBCC_A12 (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): CBCC_A12, type code %A, sha256 `982430fc7010b89e…`

~~~~text
47: PHASE CBCC_A12 %A 2 1 1 !
48: CONST CBCC_A12 : MN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
_assessment that models this phase_

## CUB_A13 (Mn–Sr)

- Id: `phase:mn-sr:cub-a13`; status `assigned`
- Structure: beta-Mn · A13 · cP20 · P4_132 (213); type `st:a13-beta-mn-cp20`; tier A: standard phase name; confidence high
- Stoichiometry: Mn 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 980–1470.4 K, x(Sr) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:cub-a13)

Names (2): _corpus: _corpus:phase:mn-sr:cub-a13  
_tdb: _tdb:MnSr-11Pen.tdb:CUB_A13  


### TDB models of CUB_A13 (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): CUB_A13, type code %, sha256 `982430fc7010b89e…`

~~~~text
52: PHASE CUB_A13 % 2 1 1 !
53: CONST CUB_A13 : MN : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
_assessment that models this phase_

## FCC_A1 (Mn–Sr)

- Id: `phase:mn-sr:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1470.4 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:fcc-a1)

Names (2): _corpus: _corpus:phase:mn-sr:fcc-a1  
_tdb: _tdb:MnSr-11Pen.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): FCC_A1, type code %A, sha256 `982430fc7010b89e…`

~~~~text
32: PHASE FCC_A1 %A 2 1 1 !
33: CONST FCC_A1 : MN% SR% : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
_assessment that models this phase_

## HCP_A3 (Mn–Sr)

- Id: `phase:mn-sr:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:hcp-a3)

Names (2): _corpus: _corpus:phase:mn-sr:hcp-a3  
_tdb: _tdb:MnSr-11Pen.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): HCP_A3, type code %A, sha256 `982430fc7010b89e…`

~~~~text
42: PHASE HCP_A3 %A 2 1 0.5 !
43: CONST HCP_A3 : MN SR : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
_assessment that models this phase_

## LIQUID (Mn–Sr)

- Id: `phase:mn-sr:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1045.34–2500 K, x(Sr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:mn-sr:liquid)

Names (2): _corpus: _corpus:phase:mn-sr:liquid  
_tdb: _tdb:MnSr-11Pen.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[MnSr-11Pen.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/MnSr-11Pen.tdb): LIQUID, type code %, sha256 `982430fc7010b89e…`

~~~~text
27: PHASE LIQUID:L % 1 1 !
28: CONST LIQUID:L : MN SR : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/s11669-010-9818-1](https://doi.org/10.1007/s11669-010-9818-1) Yingbiao Peng, Dongdong Zhao, Biao Hu, Liangcai Zhou, Yong Du, Tie Gang et al., Thermodynamic Modeling of the Sr-M (M = Fe, Mn, Ni, Ti, V) Systems, J. Phase Equilib. Diffus. 32, 42-47 (2011).  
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
