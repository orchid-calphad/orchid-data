# Hf–Nb phases

> Hf–Nb system: 4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/HF-NB.html · Markdown: https://data.orchid-project.org/phases/pages/HF-NB.md

4 phases (tier A 3, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=HF-NB) · [full JSON](https://data.orchid-project.org/phases/systems/HF-NB.json) · [Hf–Nb system page](https://data.orchid-project.org/systems/HF-NB.html) · [Markdown](https://data.orchid-project.org/phases/pages/HF-NB.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Hf–Nb system (4)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-hf-nb-bcc-a2); _phase:hf-nb:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–4000 K, x(Nb) 0–1 | 0 | 2 |
| [FCC_A1](#phase-hf-nb-fcc-a1); _phase:hf-nb:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 2 calculated diagram(s) | 0 | 2 |
| [HCP_A3](#phase-hf-nb-hcp-a3); _phase:hf-nb:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 2 of 2 calculated diagram(s): 300–2167.4 K, x(Nb) 0–0.05273 | 0 | 2 |
| [LIQUID](#phase-hf-nb-liquid); _phase:hf-nb:liquid_ | liquid | liquid | stable in 2 of 2 calculated diagram(s): 2338.25–4000 K, x(Nb) 0–1 | 0 | 2 |

## BCC_A2 (Hf–Nb)

- Id: `phase:hf-nb:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–4000 K, x(Nb) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:hf-nb:bcc-a2)

Names (3): _corpus: _corpus:phase:hf-nb:bcc-a2  
_tdb: _tdb:HfNb-02Gho.tdb:BCC_A2, tdb:HfNb-96Fer-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (2): PHASE and CONSTITUENT statements as written

[HfNb-02Gho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-02Gho.tdb): BCC_A2, type code %B, sha256 `82d3feb715cf22ea…`

~~~~text
31: PHASE BCC_A2 %B 2 1 3 !
32: CONST BCC_A2 : HF% NB% : VA : !
~~~~

[HfNb-96Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-96Fer-LB.tdb): BCC_A2, type code %B, sha256 `2282d630abb4fc7a…`

~~~~text
30: PHASE BCC_A2 %B 2 1 3 !
31: CONST BCC_A2 : HF% NB% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0925-8388(95)01973-1](https://doi.org/10.1016/0925-8388%2895%2901973-1) A. Fernández Guillermet, Gibbs energy coupling of phase stability and thermochemistry in the HfNb system, Journal of Alloys and Compounds 234, 111-118 (1996).  
_assessment that models this phase_
- [doi:10.1016/S0364-5916(02)80003-7](https://doi.org/10.1016/S0364-5916%2802%2980003-7) G. Ghosh, A. van de Walle, M. Asta, G.B. Olson, Calphad, 26, 491-511(2002).  
_assessment that models this phase_

## FCC_A1 (Hf–Nb)

- Id: `phase:hf-nb:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 2 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:hf-nb:fcc-a1)

Names (3): _corpus: _corpus:phase:hf-nb:fcc-a1  
_tdb: _tdb:HfNb-02Gho.tdb:FCC_A1, tdb:HfNb-96Fer-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (2): PHASE and CONSTITUENT statements as written

[HfNb-02Gho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-02Gho.tdb): FCC_A1, type code %A, sha256 `82d3feb715cf22ea…`

~~~~text
26: PHASE FCC_A1 %A 2 1 1 !
27: CONST FCC_A1 : HF NB : VA : !
~~~~

[HfNb-96Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-96Fer-LB.tdb): FCC_A1, type code %A, sha256 `2282d630abb4fc7a…`

~~~~text
25: PHASE FCC_A1 %A 2 1 1 !
26: CONST FCC_A1 : HF NB : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0925-8388(95)01973-1](https://doi.org/10.1016/0925-8388%2895%2901973-1) A. Fernández Guillermet, Gibbs energy coupling of phase stability and thermochemistry in the HfNb system, Journal of Alloys and Compounds 234, 111-118 (1996).  
_assessment that models this phase_
- [doi:10.1016/S0364-5916(02)80003-7](https://doi.org/10.1016/S0364-5916%2802%2980003-7) G. Ghosh, A. van de Walle, M. Asta, G.B. Olson, Calphad, 26, 491-511(2002).  
_assessment that models this phase_

## HCP_A3 (Hf–Nb)

- Id: `phase:hf-nb:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 300–2167.4 K, x(Nb) 0–0.05273
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:hf-nb:hcp-a3)

Names (3): _corpus: _corpus:phase:hf-nb:hcp-a3  
_tdb: _tdb:HfNb-02Gho.tdb:HCP_A3, tdb:HfNb-96Fer-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (2): PHASE and CONSTITUENT statements as written

[HfNb-02Gho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-02Gho.tdb): HCP_A3, type code %A, sha256 `82d3feb715cf22ea…`

~~~~text
36: PHASE HCP_A3 %A 2 1 0.5 !
37: CONST HCP_A3 : HF% NB : VA : !
~~~~

[HfNb-96Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-96Fer-LB.tdb): HCP_A3, type code %A, sha256 `2282d630abb4fc7a…`

~~~~text
35: PHASE HCP_A3 %A 2 1 0.5 !
36: CONST HCP_A3 : HF% NB : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0925-8388(95)01973-1](https://doi.org/10.1016/0925-8388%2895%2901973-1) A. Fernández Guillermet, Gibbs energy coupling of phase stability and thermochemistry in the HfNb system, Journal of Alloys and Compounds 234, 111-118 (1996).  
_assessment that models this phase_
- [doi:10.1016/S0364-5916(02)80003-7](https://doi.org/10.1016/S0364-5916%2802%2980003-7) G. Ghosh, A. van de Walle, M. Asta, G.B. Olson, Calphad, 26, 491-511(2002).  
_assessment that models this phase_

## LIQUID (Hf–Nb)

- Id: `phase:hf-nb:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 2 of 2 calculated diagram(s): 2338.25–4000 K, x(Nb) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:hf-nb:liquid)

Names (3): _corpus: _corpus:phase:hf-nb:liquid  
_tdb: _tdb:HfNb-02Gho.tdb:LIQUID, tdb:HfNb-96Fer-LB.tdb:LIQUID  


### TDB models of LIQUID (2): PHASE and CONSTITUENT statements as written

[HfNb-02Gho.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-02Gho.tdb): LIQUID, type code %, sha256 `82d3feb715cf22ea…`

~~~~text
21: PHASE LIQUID:L % 1 1 !
22: CONST LIQUID:L : HF NB : !
~~~~

[HfNb-96Fer-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/HfNb-96Fer-LB.tdb): LIQUID, type code %, sha256 `2282d630abb4fc7a…`

~~~~text
20: PHASE LIQUID:L % 1 1 !
21: CONST LIQUID:L : HF NB : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/0925-8388(95)01973-1](https://doi.org/10.1016/0925-8388%2895%2901973-1) A. Fernández Guillermet, Gibbs energy coupling of phase stability and thermochemistry in the HfNb system, Journal of Alloys and Compounds 234, 111-118 (1996).  
_assessment that models this phase_
- [doi:10.1016/S0364-5916(02)80003-7](https://doi.org/10.1016/S0364-5916%2802%2980003-7) G. Ghosh, A. van de Walle, M. Asta, G.B. Olson, Calphad, 26, 491-511(2002).  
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
