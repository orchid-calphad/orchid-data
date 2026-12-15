# Al<sub>2</sub>O<sub>3</sub>-SiO<sub>2</sub> (v0.2): origin and calculation domain

This note describes `Al2O3-SiO2.dat` in this folder (SHA-256 `e79e0b71e52ed03284c451a60eebbb2023f8cb47766ffae7846cc7a4f160dc22`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `SIO2-ALO1.5-LIQUID` | MQMQA (SUBQ), one anion | SiO<sub>2</sub> and AlO<sub>1.5</sub> as in the CaO-SiO<sub>2</sub> and CaO-Al<sub>2</sub>O<sub>3</sub> assessments | fitted here: three excess terms | Bowen and Greig 1924 quench brackets, Tables Ia and Ib |
| `SIO2_CRISTOBALITE` | stoichiometric | as for the liquid end member | none | - |
| `AL2O3_CORUNDUM` | stoichiometric | as for the liquid end member | none | - |
| `AL6SI2O13` | stoichiometric (mullite) | Robie and Hemingway 1995, USGS Bulletin 2131, Haas-Fisher C<sub>p</sub> with the T^-0.5 term | none | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** Bowen and Greig (1924) liquidus brackets, from the eutectic at 1818 K to the corundum liquidus at 2185 K.
- **Recommended temperature range.** 298.15-2200 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Liquidus data span 5-70.6 wt% Al<sub>2</sub>O<sub>3</sub>, x(AlO<sub>1.5</sub>) approximately 0.06-0.74. Between that and pure Al<sub>2</sub>O<sub>3</sub> only the corundum end member constrains the liquidus.
- **End members.** Mullite from Robie and Hemingway (1995), reproduced within 7 J/mol to 1800 K. SiO<sub>2</sub> and AlO<sub>1.5</sub> as in the CaO-SiO2 and CaO-Al2O3 assessments. The cristobalite function agrees with the Robie and Hemingway table within 12.6 J/mol over 600-1800 K.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Volatilization of SiO<sub>2</sub> above approximately 2000-2200 K is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- Model eutectic 1846 K compared with 1818 K measured.
- Mullite melts congruently at 2140 K in the model. The literature is split (peritectic or congruent).
- Al<sub>2</sub>SiO<sub>5</sub> polymorphs not included.

## Where the v0.8.1 note differs from the file

- The opening paragraph of the release note says the database was built from Rankin and Wright (1915). That was the basis of v0.1. The file is v0.2, fitted to Bowen and Greig (1924), as the next section of the note and the .dat header state.

License CC BY-SA 4.0, Odinzen LLC.
