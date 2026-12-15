# FeO-MgO-SiO<sub>2</sub> (combined file of v0.8.1): origin and calculation domain

This note describes `FeO-MgO-SiO2-combined.dat` in this folder (SHA-256 `1733d3de96d4a495841c4b5a0a284c40726a897cc6b15b693059408d1a4b409a`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

This is the v0.8.1 version. A refitted version, with a corrected FeO(l) treatment and corrected Bowen and Schairer (1932) FeO-SiO<sub>2</sub> data, is on the Hephaestus website and will replace it in the next tagged release.

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `FEO-MGO-SIO2-LIQUID` | MQMQA (SUBQ), one anion | FeO: Robie and Hemingway wustite with SGTE Fe, JANAF fusion, FeO(l) slope fitted below 1650 K<br>MgO: CODATA Δ<sub>f</sub>H and S<sub>298</sub>, C<sub>p</sub> fitted to JANAF, JANAF fusion, liquid ΔC<sub>p</sub> prior from de Koker and Stixrude 2009<br>SiO<sub>2</sub>: Robie and Hemingway beta-cristobalite | fitted here: MgO-SiO<sub>2</sub> and FeO-SiO<sub>2</sub> binary excesses, FeO-MgO binary term and two ternary terms | ternary terms: Bowen and Schairer 1935 Table I<br>Nafziger and Muan 1967 solidus<br>MgO-SiO<sub>2</sub>: Bowen and Andersen 1914, Greig 1927, Ol'shanskii 1951, Hageman and Oonk 1986, Belmonte 2017<br>forsterite fusion Richet, Leclerc and Benoist 1993 (doi:10.1029/93GL01836)<br>mixing enthalpy from the MatterSim MLIP, bias-corrected to Charlu, Newton and Kleppa 1975<br>FeO-SiO<sub>2</sub>: Bowen and Schairer 1932, Greig 1927<br>a(FeO) points digitized from Bjorkman 1985 Fig. 3 (doi:10.1016/0364-5916(85)90012-4<br>data points and method only, not its parameters), which replots Bodsworth 1959, Schuhmann and Ensio 1951 (doi:10.1007/BF03397323) and Distin 1971 |
| `OLIVINE` | CEF | Robie and Hemingway 1995, USGS Bulletin 2131 (forsterite, fayalite) | Wood and Kleppa 1981 subregular solution, adopted | doi:10.1016/0016-7037(81)90185-X |
| `ORTHOPYROXENE` | CEF, two sites, four end members | Robie and Hemingway 1995, USGS Bulletin 2131 (enstatite, ferrosilite)<br>enstatite C<sub>p</sub> above 800 K from Thieblot, Tequi and Richet 1999 (doi:10.2138/am-1999-5-618) | fitted here: W(M1), W(M2), exchange and reciprocal terms | Saxena and Ghose 1971<br>Nafziger and Muan 1967<br>Bohlen, Essene and Boettcher 1980<br>Chatillon-Colinet 1983<br>cross-check only: von Seckendorff and O'Neill 1993, doi:10.1007/BF00283228 |
| `MAGNESIOWUSTITE` | CEF | wustite and periclase as for the liquid | fitted here: L0, L1 | Nafziger and Muan 1967 Table 9 (activities from Hahn and Muan 1962), 1473 K |
| `CRISTOBALITE` | stoichiometric | as for the liquid end member | none | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** Liquid: Bowen and Schairer (1935) liquidus, 1515-1782 K, and the Nafziger and Muan (1967) solidus, 1472-1723 K. Solids: orthopyroxene data 773-1323 K with tie-lines at 1473 K, magnesiowustite activities at 1473 K only.
- **Recommended temperature range.** 800-1800 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Ternary liquid data span 15.6-61.9 wt% FeO, 3.1-27.6 wt% MgO and 30.7-58.3 wt% SiO<sub>2</sub>. The edges come from the binary assessments. The SiO<sub>2</sub>-rich interior above approximately 58 wt% SiO<sub>2</sub> and the MgO-rich corner have no ternary data. Iron saturation only. Fe is Fe<sup>2+</sup> throughout, with no Fe<sup>3+</sup>, so the file applies at the low oxygen potential set by metallic iron.
- **End members.** FeO from the Robie and Hemingway wustite with SGTE Fe, fitted over 400-1600 K. MgO from CODATA with a JANAF heat capacity (298-2000 K). Robie and Hemingway heat capacities hold over forsterite 298-1800 K, fayalite 298-1490 K, enstatite 298-1000 K and ferrosilite 298-800 K. Enstatite above 800 K follows Thieblot, Tequi and Richet (1999).
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Volatilization of SiO<sub>2</sub> above approximately 2000-2200 K is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- Solidus 36-42 K low. Forsterite melts at 2080 K compared with 2163 K measured.
- The FeO-SiO<sub>2</sub> two-liquid limb is off.
- SiO<sub>2</sub> C<sub>p</sub> is wrong below approximately 500 K.
- No ferric iron.
- One pyroxene phase stands in for proto-, ortho- and pigeonite.
- The ternary peritectic is 73 K low.

## Where the v0.8.1 note differs from the file

- The release note describes three stoichiometric oxides (cristobalite, periclase, wustite). The file has a magnesiowustite solution and cristobalite.
- The release note describes the enstatite correction as one term from 1000 K. In the file the orthopyroxene end members have temperature breaks at 800 K and 1360 K.
- The .dat header calls the file a validation .dat. It is the combined database shipped by the release.

License CC BY-SA 4.0, Odinzen LLC.
