# European Industrial Machine Knife Steel & Carbide Reference (DIN / EN / AISI / JIS / ISO 513)

> Open-data engineering reference tables, CSV/JSON metric specification datasets, multilingual industrial terminology (EN / DE / ES / FR), and a zero-dependency Python verification CLI — maintained by **[InduBlades](https://indublades.eu/en/)** (industrial supply desk of **TCS NEXUS, S.L.**, Valencia, Spain · EU VIES `ESB27533330`).

## What Is Included

- `data/flagship_metric_specifications.csv` & `.json` — Structured metric technical specifications (`30` industrial reference configurations, zero pricing, strictly technical engineering fields).
- `tools/blade_tco_estimator.py` — Zero-dependency Python 3 engineering calculator for quick bench/workshop verification.
- `docs/multilingual_glossary_en_de_es_fr.md` — Verified English, German, Spanish, and French industrial terminology across all product families and standards.
- Interactive web calculators, vector engineering drawings, and printable single-page A4 technical datasheets are hosted live at **[https://indublades.eu/en/](https://indublades.eu/en/)** (also in [Deutsch](https://indublades.eu/de/), [Español](https://indublades.eu/es/), and [Français](https://indublades.eu/fr/)).

## Quick CLI Usage

```bash
python3 tools/blade_tco_estimator.py --help
python3 tools/blade_tco_estimator.py
```

## DIN / EN / AISI / JIS Blade Steel & Carbide Reference

| DIN / EN Grade | AISI | JIS | Hardness | Primary Industrial Application |
| :--- | :--- | :--- | :--- | :--- |
| `1.2379 (X153CrMoV12)` | AISI D2 | JIS SKD11 | 58–62 HRC | Shredder rotor blocks, circular shear slitters, plastic granulators, scrap & timber. |
| `1.4112 (X90CrMoV18)` | AISI 440B | SUS440B | 56–58 HRC | VFFS zigzag sealing knives, flow-wrap jaws, wet/washdown packaging lines (opt. PTFE/TiN). |
| `1.3355 (HS18-0-1)` | AISI T1 (18% W HSS) | SKH2 | 62–64 HRC | Polar / Wohlenberg / IDEAL commercial paper guillotines — superior regrind life & clean offset paper |
| `1.3343 (HS6-5-2C)` | AISI M2 HSS | SKH51 | 61–64 HRC | Erema hot-die face pelletizers, high-RPM granulators & elevated-temperature cutting. |
| `1.2363 (X100CrMoV5)` | AISI A2 | SKD12 | 57–60 HRC | Heavy shock counter-knives, thick board guillotines, impact-prone granulator rotor bars. |
| `1.2344 (X40CrMoV5-1)` | AISI H13 | SKD61 | 50–54 HRC | High-temperature hot-shearing, thick hot polymer extrusion cutters & thermal-shock stations. |
| `1.3505 (100Cr6)` | AISI 52100 | SUJ2 | 60–62 HRC | Pneumatic crush-cut / score slitter wheels (Tidland / Dienes Ø76.2×Ø19.05) against hardened anvil sl |
| `DIN 1.3344 / PM-HSS (ASP23)` | M3:2 / PM23 | HAP10 / DEX20 | 62–65 HRC | High-wear pneumatic crush-cut / score slitter wheels (Tidland / Dienes) & abrasive polymer granulato |
| `Sub-Micron WC-Co (0.8 µm)` | C2/C3 Micro-Carbide | K10–K20 | 92.2 HRA (TRS ≥ 3,800 N/mm²) | BHS/Fosber/Agnati corrugated slitter discs, Zünd/Kongsberg digital blades & composite prepreg. |
| `Fine WC-Co (0.8 µm · 5% Co)` | K10 Carbide | K10 | 93.2 HRA | General-purpose solid softwood, hardwood & veneer reversible woodworking inserts. |
| `Fine WC-Co (0.8 µm · 3.5% Co)` | K05–K10 Carbide | K05 | 93.6 HRA (TRS 2,800 N/mm²) | High-speed European hardwood joinery, oak/beech planing & CNC nesting cutterheads. |
| `Ultra-Fine WC-Co (0.6 µm)` | K01–K05 Carbide | K01 | 94.3 HRA | Abrasive MDF, HDF, laminated chipboard, HPL & engineered flooring panels. |
| `Tough WC-Co (0.8 µm · 9% Co)` | K20–K30 Carbide | K20 | 91.8 HRA | Knotted softwood/hardwood, heavy leather, corrugated board & chemical fiber chopping. |
| `Y-TZP Zirconia Ceramic` | — | — | 1,250 HV | Non-magnetic, rust-free BOPP/PET film & lithium-ion battery separator slitting (zero metallic contam |
| `1.1274 (C100S)` | AISI 1095 | SK4 / SK5 | 580–610 HV | Solvent-based flexo & gravure doctor blades (30×0.15 / 40×0.20 mm) with stepped lamella tip. |


## Deep Engineering Guides (EN / DE / ES / FR)

- [DIN 1.2379 (D2) Tool Steel vs. Solid Tungsten Carbide: How to Choose Industrial Blades](https://indublades.eu/en/guides/din-1-2379-d2-vs-tungsten-carbide-industrial-blades/)
- [Single-Shaft Shredder Rotor Knife Maintenance: Rotation Timing, Cutting Gap & Chip Prevention](https://indublades.eu/en/guides/shredder-knife-wear-guide-weima-vecoplan-zerma/)
- [Troubleshooting Crushed Flutes, Paper Dust & Edge Burrs on High-Speed Corrugator Slitters](https://indublades.eu/en/guides/corrugator-slitter-knife-crushed-edges-troubleshooting/)
- [Choosing the Right Tungsten Carbide Grade for Softwood, Hardwood, MDF, HDF & Chipboard](https://indublades.eu/en/guides/tungsten-carbide-grade-selection-woodworking-iso-k01-k30/)
- [3-Hole Carbide Film Slitter Thickness Guide: Choosing Between 0.15, 0.20, 0.30 & 0.40 mm](https://indublades.eu/en/guides/3-hole-film-slitter-blade-thickness-015-020-030-040/)
- [Round vs. 10-Sided Decagonal vs. 16-Sided Carbide Rotary Blades: Preventing Fiber Pull](https://indublades.eu/en/guides/digital-cutter-round-vs-decagonal-rotary-blades/)
- [Inlaid HSS vs. Tungsten Carbide (TCT) Guillotine Knives: Bevel Angles & Cost per Cut](https://indublades.eu/en/guides/hss-vs-tct-guillotine-paper-cutting-knives/)
- [Selecting Tooth Pitch, Steel Grade (1.4112 vs. D2) & PTFE/TiN Coatings on Packaging Knives](https://indublades.eu/en/guides/toothed-packaging-knives-tooth-pitch-coatings/)
- [Flexo & Gravure Doctor Blade Selection: Carbon (C100S) vs. Stainless vs. Ceramic-Coated](https://indublades.eu/en/guides/flexo-gravure-doctor-blade-selection-carbon-stainless-ceramic/)
- [Burr-Free Lithium Battery Electrode Slitting & Technical Staple Fiber Chopping Guide](https://indublades.eu/en/guides/ev-battery-electrode-carbide-slitting-burr-prevention/)

## Open Technical Resources

- **Live Web Reference & Calculators**: https://indublades.eu/en/
- **Machine-Readable Knowledge Base (`llms.txt`)**: https://indublades.eu/llms.txt
- **Full Technical Specification Dump (`llms-full.txt`)**: https://indublades.eu/llms-full.txt
- **European B2B Supply & Ordering Documentation**: https://indublades.eu/en/eu-b2b-ordering/

---

*Maintained by InduBlades — TCS NEXUS, S.L., Calle Turia 53, Bajo Izquierda, 46008 Valencia, Spain (EU VIES: `ESB27533330` · Technical Desk: `info@indublades.eu`). All third-party OEM names or standard references are cited strictly for dimensional and engineering compatibility identification.*
