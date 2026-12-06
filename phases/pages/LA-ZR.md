# La–Zr phases

> La–Zr system: 5 phases (tier A 4, liquid 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/LA-ZR.html · Markdown: https://data.orchid-project.org/phases/pages/LA-ZR.md

5 phases (tier A 4, liquid 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=LA-ZR) · [full JSON](https://data.orchid-project.org/phases/systems/LA-ZR.json) · [La–Zr system page](https://data.orchid-project.org/systems/LA-ZR.html) · [Markdown](https://data.orchid-project.org/phases/pages/LA-ZR.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the La–Zr system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-la-zr-bcc-a2); _phase:la-zr:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 1100.28–3999.1 K, x(Zr) 0–1 | 0 | 3 |
| [DHCP](#phase-la-zr-dhcp-a3); _phase:la-zr:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 300–1125 K, x(Zr) 0–0 | 0 | 3 |
| [FCC_A1](#phase-la-zr-fcc-a1); _phase:la-zr:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 550–1209 K, x(Zr) 0–0.00077 | 0 | 3 |
| [HCP_A3](#phase-la-zr-hcp-a3); _phase:la-zr:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 3 of 3 calculated diagram(s): 300–2123.99 K, x(Zr) 0.99713–1 | 0 | 3 |
| [LIQUID](#phase-la-zr-liquid); _phase:la-zr:liquid_ | liquid | liquid | stable in 3 of 3 calculated diagram(s): 1167.24–4000 K, x(Zr) 0–1 | 0 | 3 |

## BCC_A2 (La–Zr)

- Id: `phase:la-zr:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 1100.28–3999.1 K, x(Zr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-zr:bcc-a2)

Names (4): _corpus: _corpus:phase:la-zr:bcc-a2  
_tdb: _tdb:LaZr-06Hal.tdb:BCC_A2, tdb:LaZr-16Mat.tdb:BCC_A2, tdb:LaZr-18Zhu.tdb:BCC_A2  


### TDB models of BCC_A2 (3): PHASE and CONSTITUENT statements as written

[LaZr-06Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-06Hal.tdb): BCC_A2, type code %B, sha256 `91cfbfdb7d727211…`

~~~~text
35: PHASE BCC_A2 %B 2 1 1.5 !
36: CONST BCC_A2 : LA ZR% : VA : !
~~~~

[LaZr-16Mat.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-16Mat.tdb): BCC_A2, type code %B, sha256 `4dc7f000bdc30b3d…`

~~~~text
31: PHASE BCC_A2 %B 2 1 3 !
32: CONST BCC_A2 : LA ZR% : VA : !
~~~~

[LaZr-18Zhu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-18Zhu.tdb): BCC_A2, type code %B, sha256 `4bbebf2ac06417b8…`

~~~~text
32: PHASE BCC_A2 %B 2 1 3 !
33: CONST BCC_A2 : LA ZR% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2015.10.015](https://doi.org/10.1016/j.calphad.2015.10.015) N. Mattern, Y. Yokoyama, A. Mizuno, J.H. Han, O. Fabrichnaya, M. Richter, S. Kohara, Calphad, 52, 8-20(2016).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2017.10.013](https://doi.org/10.1016/j.jallcom.2017.10.013) Wen-Fei Zhu, Qun Luo, Jie-Yu Zhang, Qian Li, Phase equilibria of Mg-La-Zr system and thermal conductivity of selected alloys, Journal of Alloys and Compounds 731, 784-795 (2018).  
_assessment that models this phase_

## DHCP (La–Zr)

- Id: `phase:la-zr:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 300–1125 K, x(Zr) 0–0
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-zr:dhcp-a3)

Names (4): _corpus: _corpus:phase:la-zr:dhcp-a3  
_tdb: _tdb:LaZr-06Hal.tdb:DHCP, tdb:LaZr-16Mat.tdb:DHCP, tdb:LaZr-18Zhu.tdb:DHCP  


### TDB models of DHCP (3): PHASE and CONSTITUENT statements as written

[LaZr-06Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-06Hal.tdb): DHCP, type code %, sha256 `91cfbfdb7d727211…`

~~~~text
45: PHASE DHCP % 2 1 0.5 !
46: CONST DHCP : LA : VA : !
~~~~

[LaZr-16Mat.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-16Mat.tdb): DHCP, type code %, sha256 `4dc7f000bdc30b3d…`

~~~~text
41: PHASE DHCP % 1 1 !
42: CONST DHCP : LA% ZR : !
~~~~

[LaZr-18Zhu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-18Zhu.tdb): DHCP, type code %, sha256 `4bbebf2ac06417b8…`

~~~~text
42: PHASE DHCP % 1 1 !
43: CONST DHCP : LA% ZR : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2015.10.015](https://doi.org/10.1016/j.calphad.2015.10.015) N. Mattern, Y. Yokoyama, A. Mizuno, J.H. Han, O. Fabrichnaya, M. Richter, S. Kohara, Calphad, 52, 8-20(2016).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2017.10.013](https://doi.org/10.1016/j.jallcom.2017.10.013) Wen-Fei Zhu, Qun Luo, Jie-Yu Zhang, Qian Li, Phase equilibria of Mg-La-Zr system and thermal conductivity of selected alloys, Journal of Alloys and Compounds 731, 784-795 (2018).  
_assessment that models this phase_

## FCC_A1 (La–Zr)

- Id: `phase:la-zr:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 550–1209 K, x(Zr) 0–0.00077
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-zr:fcc-a1)

Names (4): _corpus: _corpus:phase:la-zr:fcc-a1  
_tdb: _tdb:LaZr-06Hal.tdb:FCC_A1, tdb:LaZr-16Mat.tdb:FCC_A1, tdb:LaZr-18Zhu.tdb:FCC_A1  


### TDB models of FCC_A1 (3): PHASE and CONSTITUENT statements as written

[LaZr-06Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-06Hal.tdb): FCC_A1, type code %A, sha256 `91cfbfdb7d727211…`

~~~~text
29: PHASE FCC_A1 %A 2 1 1 !
30: CONST FCC_A1 : LA% ZR : VA : !
~~~~

[LaZr-16Mat.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-16Mat.tdb): FCC_A1, type code %A, sha256 `4dc7f000bdc30b3d…`

~~~~text
26: PHASE FCC_A1 %A 2 1 1 !
27: CONST FCC_A1 : LA% ZR : VA : !
~~~~

[LaZr-18Zhu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-18Zhu.tdb): FCC_A1, type code %A, sha256 `4bbebf2ac06417b8…`

~~~~text
27: PHASE FCC_A1 %A 2 1 1 !
28: CONST FCC_A1 : LA% ZR : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2015.10.015](https://doi.org/10.1016/j.calphad.2015.10.015) N. Mattern, Y. Yokoyama, A. Mizuno, J.H. Han, O. Fabrichnaya, M. Richter, S. Kohara, Calphad, 52, 8-20(2016).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2017.10.013](https://doi.org/10.1016/j.jallcom.2017.10.013) Wen-Fei Zhu, Qun Luo, Jie-Yu Zhang, Qian Li, Phase equilibria of Mg-La-Zr system and thermal conductivity of selected alloys, Journal of Alloys and Compounds 731, 784-795 (2018).  
_assessment that models this phase_

## HCP_A3 (La–Zr)

- Id: `phase:la-zr:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 300–2123.99 K, x(Zr) 0.99713–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-zr:hcp-a3)

Names (4): _corpus: _corpus:phase:la-zr:hcp-a3  
_tdb: _tdb:LaZr-06Hal.tdb:HCP_A3, tdb:LaZr-16Mat.tdb:HCP_A3, tdb:LaZr-18Zhu.tdb:HCP_A3  


### TDB models of HCP_A3 (3): PHASE and CONSTITUENT statements as written

[LaZr-06Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-06Hal.tdb): HCP_A3, type code %, sha256 `91cfbfdb7d727211…`

~~~~text
40: PHASE HCP_A3 % 2 1 0.5 !
41: CONST HCP_A3 : ZR : VA : !
~~~~

[LaZr-16Mat.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-16Mat.tdb): HCP_A3, type code %, sha256 `4dc7f000bdc30b3d…`

~~~~text
36: PHASE HCP_A3 % 2 1 0.5 !
37: CONST HCP_A3 : LA ZR% : VA : !
~~~~

[LaZr-18Zhu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-18Zhu.tdb): HCP_A3, type code %, sha256 `4bbebf2ac06417b8…`

~~~~text
37: PHASE HCP_A3 % 2 1 0.5 !
38: CONST HCP_A3 : LA ZR% : VA : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2015.10.015](https://doi.org/10.1016/j.calphad.2015.10.015) N. Mattern, Y. Yokoyama, A. Mizuno, J.H. Han, O. Fabrichnaya, M. Richter, S. Kohara, Calphad, 52, 8-20(2016).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2017.10.013](https://doi.org/10.1016/j.jallcom.2017.10.013) Wen-Fei Zhu, Qun Luo, Jie-Yu Zhang, Qian Li, Phase equilibria of Mg-La-Zr system and thermal conductivity of selected alloys, Journal of Alloys and Compounds 731, 784-795 (2018).  
_assessment that models this phase_

## LIQUID (La–Zr)

- Id: `phase:la-zr:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 3 of 3 calculated diagram(s): 1167.24–4000 K, x(Zr) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:la-zr:liquid)

Names (4): _corpus: _corpus:phase:la-zr:liquid  
_tdb: _tdb:LaZr-06Hal.tdb:LIQUID, tdb:LaZr-16Mat.tdb:LIQUID, tdb:LaZr-18Zhu.tdb:LIQUID  


### TDB models of LIQUID (3): PHASE and CONSTITUENT statements as written

[LaZr-06Hal.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-06Hal.tdb): LIQUID, type code %, sha256 `91cfbfdb7d727211…`

~~~~text
24: PHASE LIQUID:L % 1 1 !
25: CONST LIQUID:L : LA ZR : !
~~~~

[LaZr-16Mat.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-16Mat.tdb): LIQUID, type code %, sha256 `4dc7f000bdc30b3d…`

~~~~text
21: PHASE LIQUID:L % 1 1 !
22: CONST LIQUID:L : LA ZR : !
~~~~

[LaZr-18Zhu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/LaZr-18Zhu.tdb): LIQUID, type code %, sha256 `4bbebf2ac06417b8…`

~~~~text
22: PHASE LIQUID:L % 1 1 !
23: CONST LIQUID:L : LA ZR : !
~~~~

Example references (2 of 2; assessments first): 

- [doi:10.1016/j.calphad.2015.10.015](https://doi.org/10.1016/j.calphad.2015.10.015) N. Mattern, Y. Yokoyama, A. Mizuno, J.H. Han, O. Fabrichnaya, M. Richter, S. Kohara, Calphad, 52, 8-20(2016).  
_assessment that models this phase_
- [doi:10.1016/j.jallcom.2017.10.013](https://doi.org/10.1016/j.jallcom.2017.10.013) Wen-Fei Zhu, Qun Luo, Jie-Yu Zhang, Qian Li, Phase equilibria of Mg-La-Zr system and thermal conductivity of selected alloys, Journal of Alloys and Compounds 731, 784-795 (2018).  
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
