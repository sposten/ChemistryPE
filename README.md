# ChemistryPE — The "Pro Enough" Guide to Chemistry

A friendly, practical, zero-gatekeeping introduction to general chemistry built for curious students, engineers, and adult learners—from lab safety, atomic maps, and 3D molecular shapes to stoichiometry, gases, thermodynamics, pH buffers, electrochemistry, and five quantified kitchen-chemistry experiments.

## Files in This Repository

- **[`pro-enough-chemistry-guide.md`](pro-enough-chemistry-guide.md)** — Full Markdown source (with MathJax `mhchem` chemical equations, 10 custom SVG figures, 3 Mermaid diagrams, worked examples, and exercises).
- **[`pro-enough-chemistry-guide.html`](pro-enough-chemistry-guide.html)** — Standalone, offline, print-ready HTML handout (all SVGs and equations embedded).
- **[`pro-enough-chemistry-guide.pdf`](pro-enough-chemistry-guide.pdf)** — Ready-to-share Letter-size PDF edition.
- **[`figures/`](figures/)** — All 10 custom vector SVG figures and [`figures/make_figures.py`](figures/make_figures.py) to regenerate them from scratch.

## What's Inside

1. **Part 1: Foundations, Safety & the Atomic Map (§1–5)** — Why chemistry matters (90-second history from alchemy and Lavoisier to Mendeleev), lab and household chemical safety first (bleach incompatibilities, PPE, reading an SDS), matter/mixtures/phases and water's anomalous phase diagram, inside the atom (isotopes, ions, orbitals, valence electrons), and reading the periodic table like a map.
2. **Part 2: Bonding, 3D Shape & Why Molecules Stick Together (§6–10)** — Ionic, covalent, and metallic bonding on the electronegativity continuum, Lewis structures, formal charge, and resonance, 3D VSEPR geometries and molecular polarity, intermolecular forces (why water boils high, ice floats, and soap forms micelles), and systematic naming without losing your mind.
3. **Part 3: Counting, Balancing & Reacting (§11–16)** — The mole and molar mass, balancing chemical equations cleanly, stoichiometry, limiting reactants, and percent yield via the Mole Bridge, solutions/molarity/dilutions ($M_1V_1 = M_2V_2$), the four big reaction families (precipitation & net ionic equations, neutralization, combustion, redox), and oxidation numbers.
4. **Part 4: Gases, Energy, Speed, Equilibrium, Acids & Electricity (§17–23)** — Kinetic molecular theory and the ideal gas law ($PV = nRT$), thermochemistry, calorimetry, and Hess's Law, entropy and Gibbs free energy ($\Delta G = \Delta H - T\Delta S$), chemical kinetics, activation energy, catalysts, and half-life, dynamic equilibrium ($K$, $Q$, ICE tables, Le Châtelier's principle), acids, bases, pH, buffers, and titration curves, and electrochemistry (galvanic cells, batteries, corrosion, electrolysis).
5. **Part 5: Running Hands-On Project — The Kitchen Chemistry Lab (§24–29)** — Five strictly safe, quantified home experiments (vinegar + baking soda $\ce{CO2}$ stoichiometry & limiting reactants; red-cabbage anthocyanin pH scale & household buffer test; sucrose vs. salt solubility curves & supersaturated rock-candy crystals; effervescent-tablet temperature & surface-area kinetics; copper/zinc lemon & saltwater voltaic cells measured with a multimeter) plus a real-world pantry label and myth audit.
6. **Part 6: Real-World Chemistry & Troubleshooting (§30–33)** — Polymers, alloys, semiconductors, batteries, municipal water treatment, and atmospheric chemistry; where chemistry goes next (Organic, Analytical, Physical, Biochemistry); digital checking with scientific calculators, Python, PubChem, and PhET; and the **"My calculation or experiment went wrong — now what?"** troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Chemistry Cheat Sheet (constants, SI conversions, core equations by job, polyatomic ions, solubility rules, strong acids/bases, and standard reduction potentials).
8. **Appendix B:** Complete A–Z Glossary of Chemistry Terms.
9. **Appendix C:** Where to Learn More (real textbooks, free reference sites, interactive simulations, YouTube channels, and companion Pro Enough guides).
10. **Appendix D:** Worked Answers to Every Try It Yourself Problem.

## Build From Source

Regenerate figures (optional) and compile standalone HTML + PDF using the Pro Enough build kit:

```bash
MPLCONFIGDIR=/tmp/mpl uv run --offline --no-project --with matplotlib --with numpy --with scipy python figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/ChemistryPE/pro-enough-chemistry-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-chemistry-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
