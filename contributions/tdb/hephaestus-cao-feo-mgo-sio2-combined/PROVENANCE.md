# CaO-FeO-MgO-SiO<sub>2</sub> (combined file of v0.8.1): origin and calculation domain

This note describes `CaO-FeO-MgO-SiO2-combined.dat` in this folder (SHA-256 `4cf0ad0d425b4432445ed4d03d6365ed5674ffdf1cba67614e471548c24bdc0c`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md` and `PROVENANCE_combined_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

This is the v0.8.1 version. A refitted version, with a corrected FeO(l) treatment and corrected Bowen and Schairer (1932) FeO-SiO<sub>2</sub> data, is on the Hephaestus website and will replace it in the next tagged release.

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `CAO-FEO-MGO-SIO2-LIQUID` | MQMQA (SUBQ), one anion | FeO: Robie and Hemingway wustite with SGTE Fe, JANAF fusion, FeO(l) slope fitted below 1650 K<br>MgO: CODATA Δ<sub>f</sub>H and S<sub>298</sub>, C<sub>p</sub> fitted to JANAF, JANAF fusion, liquid ΔC<sub>p</sub> prior from de Koker and Stixrude 2009<br>SiO<sub>2</sub>: Robie and Hemingway beta-cristobalite<br>CaO as in the CaO-SiO<sub>2</sub> assessment | FeO-MgO-SiO<sub>2</sub> liquid as in FeO-MgO-SiO<sub>2</sub>-combined, plus CaO-SiO<sub>2</sub> (fitted here), CaO-MgO and two CaO-MgO-SiO<sub>2</sub> ternary terms (fitted here)<br>CaO-FeO ideal<br>no quaternary term | ternary terms: Bowen and Schairer 1935 Table I<br>Nafziger and Muan 1967 solidus<br>MgO-SiO<sub>2</sub>: Bowen and Andersen 1914, Greig 1927, Ol'shanskii 1951, Hageman and Oonk 1986, Belmonte 2017<br>forsterite fusion Richet, Leclerc and Benoist 1993 (doi:10.1029/93GL01836)<br>mixing enthalpy from the MatterSim MLIP, bias-corrected to Charlu, Newton and Kleppa 1975<br>FeO-SiO<sub>2</sub>: Bowen and Schairer 1932, Greig 1927<br>a(FeO) points digitized from Bjorkman 1985 Fig. 3 (doi:10.1016/0364-5916(85)90012-4<br>data points and method only, not its parameters), which replots Bodsworth 1959, Schuhmann and Ensio 1951 (doi:10.1007/BF03397323) and Distin 1971<br>CaO-MgO-SiO<sub>2</sub> terms: Bowen 1914, 40 liquidus points<br>CaO-SiO<sub>2</sub>: Abdul et al. 2023 invariants, Greig 1927, Kay and Taylor 1960 (doi:10.1039/tf9605601372), Stolyarova 1991 (doi:10.1149/1.2085485), a low-weight MLIP anchor |
| `OLIVINE` | CEF | Robie and Hemingway 1995, USGS Bulletin 2131 (forsterite, fayalite) | Wood and Kleppa 1981 subregular solution, adopted | doi:10.1016/0016-7037(81)90185-X |
| `ORTHOPYROXENE` | CEF, two sites, four end members | Robie and Hemingway 1995, USGS Bulletin 2131 (enstatite, ferrosilite)<br>enstatite C<sub>p</sub> above 800 K from Thieblot, Tequi and Richet 1999 (doi:10.2138/am-1999-5-618) | fitted here: W(M1), W(M2), exchange and reciprocal terms | Saxena and Ghose 1971<br>Nafziger and Muan 1967<br>Bohlen, Essene and Boettcher 1980<br>Chatillon-Colinet 1983<br>cross-check only: von Seckendorff and O'Neill 1993, doi:10.1007/BF00283228 |
| `CLINOPYROXENE` | CEF | Robie and Hemingway 1995, USGS Bulletin 2131 (diopside, hedenbergite) | ideal mixing | cross-check only: Navrotsky and Coons 1976, doi:10.1016/0016-7037(76)90162-9 |
| `MAGNESIOWUSTITE` | CEF | wustite and periclase as for the liquid | fitted here: L0, L1 | Nafziger and Muan 1967 Table 9 (activities from Hahn and Muan 1962), 1473 K |
| `CRISTOBALITE` | stoichiometric | as for the liquid end member | none | - |
| `LIME` | stoichiometric | as for the liquid end member | none | - |
| `WOLLASTONITE` | stoichiometric | Robie and Hemingway 1995, USGS Bulletin 2131 | none | - |
| `RANKINITE` | stoichiometric | Robie and Hemingway 1995, USGS Bulletin 2131 | Δ<sub>f</sub>H shifted -1.77 kJ in the fit | - |
| `LARNITE` | stoichiometric | Robie and Hemingway 1995, USGS Bulletin 2131 | none | - |
| `HATRURITE` | stoichiometric | Robie and Hemingway 1995, USGS Bulletin 2131 | none | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** CaO-MgO-SiO<sub>2</sub> face: Bowen (1914), 40 liquidus points, 1635-1893 K. FeO-MgO-SiO<sub>2</sub> face and solids as in the FeO-MgO-SiO<sub>2</sub> database (1472-1782 K liquid, 773-1473 K solids).
- **Recommended temperature range.** 800-1900 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Supported near the FeO-MgO-SiO<sub>2</sub> face and along the CaMgSi<sub>2</sub>O<sub>6</sub>-MgSiO<sub>3</sub> join with up to 30 wt% SiO<sub>2</sub> or Mg<sub>2</sub>SiO<sub>4</sub> added. CaO-FeO is ideal and the CaO-FeO-SiO<sub>2</sub> face has no ternary term, which gives that face a two-liquid region no measurement supports. Do not use the file for CaO- and FeO-rich melts. The quaternary interior is a prediction. Iron saturation only, with no Fe<sup>3+</sup>.
- **End members.** As in FeO-MgO-SiO<sub>2</sub>, with CaO as in the CaO-SiO<sub>2</sub> assessment and the calcium silicates from Robie and Hemingway (1995). Larnite has a temperature break at 1710 K (the alpha' to alpha Ca<sub>2</sub>SiO<sub>4</sub> transition).
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Volatilization of SiO<sub>2</sub> above approximately 2000-2200 K is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- CaO-FeO is ideal, which gives a spurious two-liquid region on the CaO-FeO-SiO<sub>2</sub> face.
- The quaternary interior is a prediction.
- Forsterite melts 83 K low.

## Where the v0.8.1 note differs from the file

- The release keeps two notes. PROVENANCE.md describes the liquid. PROVENANCE_combined.md, for the combined file, is out of date. The .dat header points to PROVENANCE.md.
- PROVENANCE_combined.md lists periclase and wustite. The file has a magnesiowustite solution.
- PROVENANCE_combined.md says rankinite and hatrurite are a later step and counts eight phases. The file has 11, including wollastonite, rankinite, larnite and hatrurite.
- PROVENANCE_combined.md describes a CaO(l) interval fitted so diopside melts at 1670 K, and forsterite melting at 2163 K. The liquid note says there has been no CaO(l) correction since 2026-09-29 and that forsterite melts 83 K low. The file agrees with the liquid note.

License CC BY-SA 4.0, Odinzen LLC.
