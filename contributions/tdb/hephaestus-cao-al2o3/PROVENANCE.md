# CaO-Al<sub>2</sub>O<sub>3</sub> (v0.2 (dry)): origin and calculation domain

This note describes `CaO-Al2O3.dat` in this folder (SHA-256 `9925fc08fcfdea5131f42cb29e3b8751d22e80ee75c99be0a8347ab8e36fd5c0`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `CAO-ALO1.5-LIQUID` | MQMQA (SUBQ), one anion | CaO: CODATA Δ<sub>f</sub>H and S<sub>298</sub>, Haas-Fisher C<sub>p</sub>, T<sub>m</sub> 2845 K (CRC), fusion 79.5 kJ (JANAF)<br>AlO<sub>1.5</sub>: Δ<sub>f</sub>H TKV/JANAF/CODATA, S<sub>298</sub> CODATA, C<sub>p</sub> Kelley, fusion Barin 1995 / JANAF | fitted here: five a + bT excess terms | Jerebtsov and Mikhailov 2001 dry DTA invariants and fusion heats, doi:10.1016/S0272-8842(00)00037-7<br>Shepherd, Rankin and Wright 1909 liquidus |
| `CAO_SOLID` | stoichiometric | as for the liquid end member | none | - |
| `AL2O3_CORUNDUM` | stoichiometric | as for the liquid end member | none | - |
| `CA3AL2O6` | stoichiometric | measured Δ<sub>f</sub>H from oxides (Coughlin 1956), S<sub>298</sub> Barin, Maier-Kelley C<sub>p</sub> | Δ<sub>f</sub>H shifted in the fit (fitted, not measured) | - |
| `CAAL2O4` | stoichiometric | measured Δ<sub>f</sub>H from oxides (Coughlin 1956), S<sub>298</sub> Barin, C<sub>p</sub> Bonnickson 1955 | Δ<sub>f</sub>H shifted in the fit (fitted, not measured) | - |
| `CAAL4O7` | stoichiometric | measured Δ<sub>f</sub>H from oxides (Geiger 1988), S<sub>298</sub> Barin, Maier-Kelley C<sub>p</sub> | Δ<sub>f</sub>H shifted in the fit (fitted, not measured) | - |
| `CAAL12O19` | stoichiometric (hibonite) | oxide sum, Geiger 1988 | Δ<sub>f</sub>H and ΔS fitted | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** Jerebtsov and Mikhailov (2001) DTA invariants and fusion heats, 1644-2125 K. Shepherd, Rankin and Wright (1909) liquidus, approximately 1710-1852 K after their 13 K scale correction. Bonnickson (1955) heat contents, 298-1800 K.
- **Recommended temperature range.** 298.15-2150 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Data span 16.5-58 wt% CaO, x(AlO<sub>1.5</sub>) approximately 0.44-0.85. Dry slags only. Ca<sub>12</sub>Al<sub>14</sub>O<sub>33</sub> is left out because it is stable only when the solid holds water or oxygen, so the file does not describe moist or oxidizing conditions.
- **End members.** CaO from CODATA with a Haas-Fisher heat capacity and the CRC melting point (2845 K). Al<sub>2</sub>O<sub>3</sub> from TKV, JANAF and CODATA with a Kelley heat capacity. No temperature range is stated for either beyond the data above. Hibonite has no measured heat capacity.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- Dry slags only. Ca<sub>12</sub>Al<sub>14</sub>O<sub>33</sub> is left out.
- Hibonite melts 65 K high with too small a fusion heat. CaAl<sub>2</sub>O<sub>4</sub> breaks down 41 K low.
- Liquid activities are not constrained by any measurement.

## Where the v0.8.1 note differs from the file

- The release note keeps its v0.1 sections, marked as history. They list Ca<sub>12</sub>Al<sub>14</sub>O<sub>33</sub>, say hibonite is not included and give compound heat capacities fitted to 298-1000 K. The file is v0.2, without Ca<sub>12</sub>Al<sub>14</sub>O<sub>33</sub> and with hibonite (CaAl<sub>12</sub>O<sub>19</sub>).

License CC BY-SA 4.0, Odinzen LLC.
