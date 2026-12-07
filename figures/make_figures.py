#!/usr/bin/env python3
"""Generate all 10 SVG figures for The "Pro Enough" Guide to Chemistry.

Run with:
  MPLCONFIGDIR=/tmp/mpl uv run --offline --no-project --with matplotlib --with numpy --with scipy python figures/make_figures.py
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("SVG")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parent

# Consistent Pro Enough palette
BLUE = "#2563eb"
BLUE_SOFT = "#eff6ff"
RED = "#dc2626"
RED_SOFT = "#fef2f2"
GREEN = "#16a34a"
GREEN_SOFT = "#f0fdf4"
AMBER = "#d97706"
AMBER_SOFT = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_SOFT = "#f5f3ff"
INK = "#0f172a"
SLATE = "#475569"
BORDER = "#cbd5e1"
SURFACE = "#f8fafc"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "font.size": 10,
    "axes.edgecolor": SLATE,
    "axes.linewidth": 1.0,
    "axes.labelcolor": INK,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def save_svg(name: str, svg_text: str) -> None:
    p = OUT / name
    p.write_text(svg_text.strip() + "\n", encoding="utf-8")
    print(f"wrote {p.name}")


# ---------------------------------------------------------------------------
# Fig 01: Phase Diagram — Typical Substance vs. Water (matplotlib)
# ---------------------------------------------------------------------------
def make_fig01_phase_diagram() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.4), dpi=150)
    fig.subplots_adjust(wspace=0.28, left=0.08, right=0.98, top=0.86, bottom=0.17)

    # Panel A: Typical substance (CO2-like positive solid-liquid slope)
    t_sub = np.linspace(0.5, 3.2, 80)
    p_sub = 0.08 * np.exp(0.78 * t_sub)
    tp_t, tp_p = 3.2, 0.08 * np.exp(0.78 * 3.2)

    t_vap = np.linspace(tp_t, 7.6, 80)
    p_vap = tp_p + 0.35 * (t_vap - tp_t) ** 1.65
    cp_t, cp_p = t_vap[-1], p_vap[-1]

    t_fus = np.linspace(tp_t, 4.3, 40)
    p_fus = tp_p + 7.2 * (t_fus - tp_t)

    ax1.plot(t_sub, p_sub, color=BLUE, lw=2.2)
    ax1.plot(t_vap, p_vap, color=BLUE, lw=2.2)
    ax1.plot(t_fus, p_fus, color=BLUE, lw=2.2)
    ax1.plot([tp_t], [tp_p], "o", color=RED, ms=6, zorder=5)
    ax1.plot([cp_t], [cp_p], "o", color=AMBER, ms=6, zorder=5)

    ax1.text(1.5, 5.2, "SOLID", color=INK, fontweight="bold", fontsize=10, ha="center")
    ax1.text(5.4, 5.8, "LIQUID", color=BLUE, fontweight="bold", fontsize=10, ha="center")
    ax1.text(6.8, 1.3, "GAS", color=SLATE, fontweight="bold", fontsize=10, ha="center")
    ax1.text(8.4, 7.8, "Supercritical\nfluid", color=AMBER, fontsize=8.5, ha="center", fontweight="bold")
    ax1.annotate("Triple\npoint", xy=(tp_t, tp_p), xytext=(1.1, 2.2),
                 fontsize=8.5, color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))
    ax1.annotate("Critical\npoint", xy=(cp_t, cp_p), xytext=(5.6, 8.2),
                 fontsize=8.5, color=AMBER, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.1))
    ax1.text(4.45, 7.2, "Positive\nslope", fontsize=8, color=BLUE, ha="left")
    ax1.set_title("Typical Substance (e.g., CO₂)", fontsize=10.5, fontweight="bold", color=INK, pad=8)

    # Panel B: Water (negative solid-liquid slope!)
    t_sub2 = np.linspace(0.5, 3.6, 80)
    p_sub2 = 0.08 * np.exp(0.70 * t_sub2)
    tp_t2, tp_p2 = 3.6, 0.08 * np.exp(0.70 * 3.6)

    t_vap2 = np.linspace(tp_t2, 7.8, 80)
    p_vap2 = tp_p2 + 0.34 * (t_vap2 - tp_t2) ** 1.65
    cp_t2, cp_p2 = t_vap2[-1], p_vap2[-1]

    t_fus2 = np.linspace(tp_t2, 2.5, 40)
    p_fus2 = tp_p2 + 7.2 * (tp_t2 - t_fus2)

    ax2.plot(t_sub2, p_sub2, color=BLUE, lw=2.2)
    ax2.plot(t_vap2, p_vap2, color=BLUE, lw=2.2)
    ax2.plot(t_fus2, p_fus2, color=RED, lw=2.4)
    ax2.axhline(3.2, color=SLATE, ls="--", lw=1.0, alpha=0.7)
    ax2.text(9.3, 3.4, "1 atm", fontsize=8, color=SLATE, ha="right")

    ax2.plot([tp_t2], [tp_p2], "o", color=RED, ms=6, zorder=5)
    ax2.plot([cp_t2], [cp_p2], "o", color=AMBER, ms=6, zorder=5)

    ax2.text(1.3, 5.2, "SOLID\n(ice)", color=INK, fontweight="bold", fontsize=9.5, ha="center")
    ax2.text(5.3, 5.8, "LIQUID", color=BLUE, fontweight="bold", fontsize=10, ha="center")
    ax2.text(7.0, 1.3, "GAS", color=SLATE, fontweight="bold", fontsize=10, ha="center")
    ax2.annotate("Negative slope:\npressure melts ice!", xy=(2.95, 5.8), xytext=(3.7, 8.2),
                 fontsize=8.2, color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))
    ax2.annotate("0.01 °C", xy=(tp_t2, tp_p2), xytext=(1.5, 1.6),
                 fontsize=8.2, color=RED,
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.0))
    ax2.set_title("Water (H₂O) — The Famous Exception", fontsize=10.5, fontweight="bold", color=INK, pad=8)

    for ax in (ax1, ax2):
        ax.set_xlim(0.2, 9.6)
        ax.set_ylim(0, 9.6)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("Temperature (T) →", fontsize=9.5, labelpad=6)
        ax.set_ylabel("Pressure (P) →", fontsize=9.5, labelpad=4)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.savefig(OUT / "fig01_phase_diagram.svg", format="svg")
    plt.close(fig)
    print("wrote fig01_phase_diagram.svg")


# ---------------------------------------------------------------------------
# Fig 02: Periodic Table Blocks & Trends Map (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig02_periodic_trends() -> None:
    # Crisp schematic periodic table (18 cols x 7 rows) showing s, p, d, f blocks + trend arrows
    W, H = 720, 395
    ox, oy = 74, 88
    cw, ch = 32, 32

    cells = []
    # Block colors
    s_fill, s_stroke = "#dbeafe", "#2563eb"
    d_fill, d_stroke = "#fef3c7", "#d97706"
    p_fill, p_stroke = "#dcfce7", "#16a34a"
    ng_fill, ng_stroke = "#ede9fe", "#7c3aed"
    f_fill, f_stroke = "#fee2e2", "#dc2626"

    key_els = {
        (0, 0): "H", (17, 0): "He",
        (0, 1): "Li", (1, 1): "Be", (12, 1): "B", (13, 1): "C", (14, 1): "N", (15, 1): "O", (16, 1): "F", (17, 1): "Ne",
        (0, 2): "Na", (1, 2): "Mg", (12, 2): "Al", (13, 2): "Si", (14, 2): "P", (15, 2): "S", (16, 2): "Cl", (17, 2): "Ar",
        (0, 3): "K", (1, 3): "Ca", (7, 3): "Fe", (10, 3): "Cu", (11, 3): "Zn", (16, 3): "Br", (17, 3): "Kr",
        (0, 4): "Rb", (10, 4): "Ag", (16, 4): "I", (17, 4): "Xe",
        (0, 5): "Cs", (10, 5): "Au", (11, 5): "Hg", (17, 5): "Rn",
        (0, 6): "Fr", (17, 6): "Og",
    }

    for r in range(7):
        for c in range(18):
            present = True
            if r == 0 and 1 <= c <= 16:
                present = False
            elif r in (1, 2) and 2 <= c <= 11:
                present = False
            if not present:
                continue

            if c <= 1 or (r == 0 and c == 0):
                fill, stroke = s_fill, s_stroke
            elif c == 17:
                fill, stroke = ng_fill, ng_stroke
            elif 2 <= c <= 11:
                fill, stroke = d_fill, d_stroke
            else:
                fill, stroke = p_fill, p_stroke

            x = ox + c * cw
            y = oy + r * ch
            sym = key_els.get((c, r), "")
            cells.append(f'<rect x="{x}" y="{y}" width="{cw-2}" height="{ch-2}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
            if sym:
                cells.append(f'<text x="{x + (cw-2)/2:.1f}" y="{y + 19}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">{sym}</text>')

    # f-block bar below
    fy = oy + 7 * ch + 14
    for i in range(14):
        x = ox + (2 + i) * cw
        cells.append(f'<rect x="{x}" y="{fy}" width="{cw-2}" height="20" rx="3" fill="{f_fill}" stroke="{f_stroke}" stroke-width="1"/>')
    cells.append(f'<text x="{ox + 9*cw}" y="{fy + 14}" text-anchor="middle" font-size="10" font-weight="700" fill="#991b1b">f-block (Lanthanides &amp; Actinides)</text>')

    # Block labels in the open gap
    gap_labels = f"""
    <text x="{ox + 1.5*cw}" y="{oy + 8}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{BLUE}">s-block</text>
    <text x="{ox + 7*cw}" y="{oy + 84}" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">d-block (Transition Metals)</text>
    <text x="{ox + 14.5*cw}" y="{oy + 8}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{GREEN}">p-block</text>
    <text x="{ox + 17.5*cw}" y="{oy - 6}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{PURPLE}">Noble</text>
    """

    # Group numbers along top (selected)
    grp_nums = ""
    for g in [1, 2, 13, 14, 15, 16, 17, 18]:
        x = ox + (g - 1) * cw + (cw - 2) / 2
        y = oy - 6 if g in (1, 18) else (oy + ch - 6 if g in (2, 13, 14, 15, 16, 17) else oy)
        if g != 18:
            grp_nums += f'<text x="{x:.1f}" y="{y}" text-anchor="middle" font-size="9" fill="{SLATE}">{g}</text>'

    # Period numbers on left
    per_nums = ""
    for r in range(7):
        y = oy + r * ch + 19
        per_nums += f'<text x="{ox - 10}" y="{y}" text-anchor="end" font-size="9.5" fill="{SLATE}">{r+1}</text>'

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  <defs>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>
    </marker>
    <marker id="arrRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>
    </marker>
    <marker id="arrGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>
    </marker>
  </defs>

  <!-- Top Trend Arrows: Ionization Energy & Electronegativity increase left -> right -->
  <line x1="{ox + 10}" y1="30" x2="{ox + 16*cw + 12}" y2="30" stroke="{RED}" stroke-width="2.4" marker-end="url(#arrRed)"/>
  <text x="{ox + 8.5*cw}" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="{RED}">Ionization Energy &amp; Electronegativity Increase → (F is highest at 4.0)</text>

  <!-- Top Trend Arrow 2: Atomic Radius decreases left -> right (so increases right -> left) -->
  <line x1="{ox + 16*cw + 12}" y1="54" x2="{ox + 10}" y2="54" stroke="{BLUE}" stroke-width="2.4" marker-end="url(#arrBlue)"/>
  <text x="{ox + 8.5*cw}" y="47" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">← Atomic Radius &amp; Metallic Character Increase</text>

  <!-- Left Vertical Trend Arrow: Atomic Radius increases down -->
  <line x1="26" y1="{oy + 10}" x2="26" y2="{oy + 6.5*cw}" stroke="{BLUE}" stroke-width="2.4" marker-end="url(#arrBlue)"/>
  <text x="16" y="{oy + 3.5*ch}" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}" transform="rotate(-90 16 {oy + 3.5*ch})">Atomic Radius Increases ↓</text>

  <!-- Right Vertical Trend Arrow: IE & EN increase up -->
  <line x1="{W - 26}" y1="{oy + 6.5*ch}" x2="{W - 26}" y2="{oy + 10}" stroke="{RED}" stroke-width="2.4" marker-end="url(#arrRed)"/>
  <text x="{W - 14}" y="{oy + 3.5*ch}" text-anchor="middle" font-size="11" font-weight="700" fill="{RED}" transform="rotate(-90 {W - 14} {oy + 3.5*ch})">IE &amp; Electronegativity Increase ↑</text>

  {''.join(cells)}
  {gap_labels}
  {grp_nums}
  {per_nums}

  <!-- Legend footer -->
  <text x="{W/2}" y="{H - 14}" text-anchor="middle" font-size="10" fill="{SLATE}">Periods (rows 1–7) = electron shells · Groups (columns 1–18) = valence-electron families · Noble gases (18) have full outer shells</text>
</svg>"""
    save_svg("fig02_periodic_trends.svg", svg)


# ---------------------------------------------------------------------------
# Fig 03: Bonding Continuum + Water Hydrogen-Bonding Network (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig03_bonding_spectrum() -> None:
    W, H = 720, 355
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  <defs>
    <linearGradient id="bondGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#dcfce7"/>
      <stop offset="50%" stop-color="#dbeafe"/>
      <stop offset="100%" stop-color="#fee2e2"/>
    </linearGradient>
    <radialGradient id="cloudPolar" cx="72%" cy="50%" r="55%">
      <stop offset="0%" stop-color="#2563eb" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#93c5fd" stop-opacity="0.12"/>
    </radialGradient>
  </defs>

  <!-- TOP PANEL: Bonding Spectrum -->
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="{INK}">A. The Bonding Continuum (Electronegativity Difference, ΔEN)</text>

  <rect x="30" y="38" width="660" height="24" rx="12" fill="url(#bondGrad)" stroke="{BORDER}" stroke-width="1"/>
  <line x1="250" y1="38" x2="250" y2="62" stroke="{SLATE}" stroke-dasharray="3,2"/>
  <line x1="470" y1="38" x2="470" y2="62" stroke="{SLATE}" stroke-dasharray="3,2"/>

  <text x="140" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#166534">Nonpolar Covalent (ΔEN &lt; 0.4)</text>
  <text x="360" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e40af">Polar Covalent (0.4 – 1.7)</text>
  <text x="580" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="#991b1b">Ionic (ΔEN &gt; 1.7)</text>

  <!-- Example 1: Cl2 equal sharing -->
  <rect x="30" y="72" width="205" height="96" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>
  <ellipse cx="132" cy="112" rx="52" ry="24" fill="#bbf7d0" fill-opacity="0.55" stroke="{GREEN}" stroke-width="1.2"/>
  <circle cx="105" cy="112" r="14" fill="{GREEN}"/><text x="105" y="116" text-anchor="middle" font-size="10.5" font-weight="700" fill="white">Cl</text>
  <circle cx="159" cy="112" r="14" fill="{GREEN}"/><text x="159" y="116" text-anchor="middle" font-size="10.5" font-weight="700" fill="white">Cl</text>
  <text x="132" y="152" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">Cl₂ (ΔEN = 0.0)</text>
  <text x="132" y="164" text-anchor="middle" font-size="9" fill="{SLATE}">Electrons shared equally</text>

  <!-- Example 2: HCl unequal sharing -->
  <rect x="257" y="72" width="205" height="96" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>
  <path d="M 305 112 C 305 96, 335 90, 378 86 C 412 83, 428 96, 428 112 C 428 128, 412 141, 378 138 C 335 134, 305 128, 305 112 Z" fill="url(#cloudPolar)" stroke="{BLUE}" stroke-width="1.2"/>
  <circle cx="326" cy="112" r="11" fill="#64748b"/><text x="326" y="116" text-anchor="middle" font-size="10" font-weight="700" fill="white">H</text>
  <circle cx="390" cy="112" r="16" fill="{BLUE}"/><text x="390" y="116" text-anchor="middle" font-size="10.5" font-weight="700" fill="white">Cl</text>
  <text x="326" y="92" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">δ+</text>
  <text x="392" y="84" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">δ−</text>
  <text x="360" y="152" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">HCl (ΔEN = 0.9)</text>
  <text x="360" y="164" text-anchor="middle" font-size="9" fill="{SLATE}">Cloud pulled toward Cl</text>

  <!-- Example 3: NaCl transfer -->
  <rect x="485" y="72" width="205" height="96" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>
  <circle cx="545" cy="112" r="16" fill="{RED_SOFT}" stroke="{RED}" stroke-width="2"/>
  <text x="545" y="116" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}">Na⁺</text>
  <circle cx="622" cy="112" r="22" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>
  <text x="622" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">Cl⁻</text>
  <text x="582" y="115" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE}">···</text>
  <text x="587" y="152" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">NaCl (ΔEN = 2.1)</text>
  <text x="587" y="164" text-anchor="middle" font-size="9" fill="{SLATE}">Electron transferred → ions attract</text>

  <!-- BOTTOM PANEL: Water Hydrogen Bonding -->
  <text x="20" y="198" font-size="12.5" font-weight="700" fill="{INK}">B. Hydrogen Bonding Between Polar Water Molecules (H₂O)</text>
  <rect x="30" y="208" width="660" height="136" rx="8" fill="{SURFACE}" stroke="{BORDER}"/>

  <!-- Molecule 1 (center) -->
  <line x1="340" y1="276" x2="308" y2="302" stroke="{INK}" stroke-width="3"/>
  <line x1="340" y1="276" x2="372" y2="302" stroke="{INK}" stroke-width="3"/>
  <circle cx="340" cy="276" r="16" fill="{RED}"/><text x="340" y="280" text-anchor="middle" font-size="11" font-weight="700" fill="white">O</text>
  <circle cx="308" cy="302" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="308" y="306" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <circle cx="372" cy="302" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="372" y="306" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <text x="340" y="254" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">δ−</text>
  <text x="292" y="316" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">δ+</text>
  <text x="388" y="316" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">δ+</text>

  <!-- Molecule 2 (left) -->
  <line x1="158" y1="276" x2="195" y2="276" stroke="{INK}" stroke-width="3"/>
  <line x1="158" y1="276" x2="142" y2="308" stroke="{INK}" stroke-width="3"/>
  <circle cx="158" cy="276" r="16" fill="{RED}"/><text x="158" y="280" text-anchor="middle" font-size="11" font-weight="700" fill="white">O</text>
  <circle cx="195" cy="276" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="195" y="280" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <circle cx="142" cy="308" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="142" y="312" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <text x="195" y="261" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">δ+</text>

  <!-- Molecule 3 (right) -->
  <line x1="518" y1="274" x2="550" y2="256" stroke="{INK}" stroke-width="3"/>
  <line x1="518" y1="274" x2="546" y2="300" stroke="{INK}" stroke-width="3"/>
  <circle cx="518" cy="274" r="16" fill="{RED}"/><text x="518" y="278" text-anchor="middle" font-size="11" font-weight="700" fill="white">O</text>
  <circle cx="550" cy="256" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="550" y="260" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <circle cx="546" cy="300" r="10" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="546" y="304" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">H</text>
  <text x="512" y="252" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">δ−</text>

  <!-- Dashed H-bonds -->
  <line x1="208" y1="276" x2="320" y2="276" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5,4"/>
  <line x1="383" y1="298" x2="500" y2="277" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5,4"/>

  <!-- Labels -->
  <text x="262" y="266" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">Hydrogen bond</text>
  <text x="262" y="292" text-anchor="middle" font-size="8.8" fill="{SLATE}">(~20 kJ/mol, intermolecular)</text>
  <text x="360" y="332" text-anchor="middle" font-size="8.8" fill="{INK}"><tspan font-weight="700">Solid line:</tspan> Covalent O–H (~460 kJ/mol)  ·  <tspan font-weight="700" fill="{BLUE}">Dashed line:</tspan> Hydrogen bond (~5% as strong, yet keeps water liquid at room temp!)</text>
</svg>"""
    save_svg("fig03_bonding_spectrum.svg", svg)


# ---------------------------------------------------------------------------
# Fig 04: VSEPR 3D Molecular Geometries (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig04_vsepr_shapes() -> None:
    W, H = 720, 295
    cards = [
        ("Linear", "CO₂", "180°", "2 bonds, 0 lone pairs", "Nonpolar (dipoles cancel)"),
        ("Trigonal Planar", "BF₃", "120°", "3 bonds, 0 lone pairs", "Nonpolar (symmetric)"),
        ("Tetrahedral", "CH₄", "109.5°", "4 bonds, 0 lone pairs", "Nonpolar (symmetric)"),
        ("Trigonal Pyramidal", "NH₃", "107°", "3 bonds, 1 lone pair", "Polar (lone pair pushes)"),
        ("Bent", "H₂O", "104.5°", "2 bonds, 2 lone pairs", "Strongly polar"),
    ]

    cw = 132
    gap = 10
    sx = 10

    parts = []
    for idx, (name, ex, ang, dom, pol) in enumerate(cards):
        x0 = sx + idx * (cw + gap)
        cx = x0 + cw / 2
        cy = 122
        parts.append(f'<rect x="{x0}" y="12" width="{cw}" height="270" rx="9" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2"/>')
        parts.append(f'<text x="{cx:.1f}" y="34" text-anchor="middle" font-size="10.8" font-weight="700" fill="{INK}">{name}</text>')
        parts.append(f'<text x="{cx:.1f}" y="50" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">{ex}</text>')

        if idx == 0:  # Linear CO2
            parts.append(f'<line x1="{cx-40}" y1="{cy-3}" x2="{cx+40}" y2="{cy-3}" stroke="{INK}" stroke-width="2.4"/>')
            parts.append(f'<line x1="{cx-40}" y1="{cy+3}" x2="{cx+40}" y2="{cy+3}" stroke="{INK}" stroke-width="2.4"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{SLATE}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10" font-weight="700" fill="white">C</text>')
            parts.append(f'<circle cx="{cx-42}" cy="{cy}" r="11" fill="{RED}"/><text x="{cx-42}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700" fill="white">O</text>')
            parts.append(f'<circle cx="{cx+42}" cy="{cy}" r="11" fill="{RED}"/><text x="{cx+42}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700" fill="white">O</text>')
            parts.append(f'<path d="M {cx-24} {cy-18} Q {cx} {cy-30} {cx+24} {cy-18}" fill="none" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="3,2"/>')
        elif idx == 1:  # Trigonal planar BF3
            pts = [(cx, cy - 42), (cx - 36, cy + 22), (cx + 36, cy + 22)]
            for px, py in pts:
                parts.append(f'<line x1="{cx}" y1="{cy}" x2="{px}" y2="{py}" stroke="{INK}" stroke-width="2.6"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{AMBER}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10" font-weight="700" fill="white">B</text>')
            for px, py in pts:
                parts.append(f'<circle cx="{px}" cy="{py}" r="10.5" fill="{GREEN}"/><text x="{px}" y="{py+3.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="white">F</text>')
        elif idx == 2:  # Tetrahedral CH4
            # top, left-back (dashed), front-left (wedge), front-right
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-42}" stroke="{INK}" stroke-width="2.6"/>')
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+36}" y2="{cy+14}" stroke="{INK}" stroke-width="2.6"/>')
            # dashed back bond
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-34}" y2="{cy+4}" stroke="{SLATE}" stroke-width="2.4" stroke-dasharray="3,3"/>')
            # wedge front bond
            parts.append(f'<polygon points="{cx},{cy+2} {cx-22},{cy+34} {cx-11},{cy+39}" fill="{INK}"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{SLATE}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10" font-weight="700" fill="white">C</text>')
            for px, py in [(cx, cy-42), (cx+36, cy+14), (cx-34, cy+4), (cx-17, cy+36)]:
                parts.append(f'<circle cx="{px}" cy="{py}" r="9.5" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="{px}" y="{py+3.5}" text-anchor="middle" font-size="9" font-weight="700" fill="{INK}">H</text>')
        elif idx == 3:  # Trigonal pyramidal NH3
            # lone pair lobe on top
            parts.append(f'<ellipse cx="{cx}" cy="{cy-28}" rx="15" ry="12" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="3,2"/>')
            parts.append(f'<circle cx="{cx-4}" cy="{cy-28}" r="2.2" fill="{AMBER}"/><circle cx="{cx+4}" cy="{cy-28}" r="2.2" fill="{AMBER}"/>')
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-34}" y2="{cy+22}" stroke="{SLATE}" stroke-width="2.2" stroke-dasharray="3,3"/>')
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+34}" y2="{cy+22}" stroke="{INK}" stroke-width="2.6"/>')
            parts.append(f'<polygon points="{cx},{cy+4} {cx-6},{cy+36} {cx+6},{cy+36}" fill="{INK}"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{BLUE}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10" font-weight="700" fill="white">N</text>')
            for px, py in [(cx-34, cy+22), (cx+34, cy+22), (cx, cy+36)]:
                parts.append(f'<circle cx="{px}" cy="{py}" r="9.5" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="{px}" y="{py+3.5}" text-anchor="middle" font-size="9" font-weight="700" fill="{INK}">H</text>')
        elif idx == 4:  # Bent H2O
            # two lone pair lobes on top-left and top-right
            parts.append(f'<ellipse cx="{cx-20}" cy="{cy-24}" rx="13" ry="10" transform="rotate(-25 {cx-20} {cy-24})" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="3,2"/>')
            parts.append(f'<circle cx="{cx-23}" cy="{cy-26}" r="2" fill="{AMBER}"/><circle cx="{cx-17}" cy="{cy-22}" r="2" fill="{AMBER}"/>')
            parts.append(f'<ellipse cx="{cx+20}" cy="{cy-24}" rx="13" ry="10" transform="rotate(25 {cx+20} {cy-24})" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="3,2"/>')
            parts.append(f'<circle cx="{cx+17}" cy="{cy-22}" r="2" fill="{AMBER}"/><circle cx="{cx+23}" cy="{cy-26}" r="2" fill="{AMBER}"/>')
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-30}" y2="{cy+28}" stroke="{INK}" stroke-width="2.8"/>')
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+30}" y2="{cy+28}" stroke="{INK}" stroke-width="2.8"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{RED}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10" font-weight="700" fill="white">O</text>')
            for px, py in [(cx-30, cy+28), (cx+30, cy+28)]:
                parts.append(f'<circle cx="{px}" cy="{py}" r="9.5" fill="#e2e8f0" stroke="{INK}" stroke-width="1.3"/><text x="{px}" y="{py+3.5}" text-anchor="middle" font-size="9" font-weight="700" fill="{INK}">H</text>')

        # Angle pill & descriptions
        parts.append(f'<rect x="{cx-28}" y="182" width="56" height="22" rx="11" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1"/>')
        parts.append(f'<text x="{cx:.1f}" y="197" text-anchor="middle" font-size="10.5" font-weight="700" fill="{BLUE}">{ang}</text>')
        parts.append(f'<text x="{cx:.1f}" y="224" text-anchor="middle" font-size="9.2" fill="{INK}">{dom}</text>')
        pol_color = RED if "Polar" in pol or "polar" in pol and "Non" not in pol else GREEN
        parts.append(f'<text x="{cx:.1f}" y="246" text-anchor="middle" font-size="9.2" font-weight="700" fill="{pol_color}">{pol}</text>')
        if idx in (3, 4):
            parts.append(f'<text x="{cx:.1f}" y="266" text-anchor="middle" font-size="8.3" fill="{AMBER}">Amber = lone e⁻ pair</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  {''.join(parts)}
</svg>"""
    save_svg("fig04_vsepr_shapes.svg", svg)


# ---------------------------------------------------------------------------
# Fig 05: The Stoichiometry Mole Bridge (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig05_mole_bridge() -> None:
    W, H = 720, 285
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  <defs>
    <marker id="mbArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>
    </marker>
    <marker id="mbArrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>
    </marker>
  </defs>

  <!-- Left inputs (Substance A) -->
  <rect x="18" y="24" width="150" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="93" y="47" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Mass of A (g)</text>
  <text x="93" y="63" text-anchor="middle" font-size="9" fill="{SLATE}">Measured on scale</text>

  <rect x="18" y="116" width="150" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="93" y="139" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Solution A (L, M)</text>
  <text x="93" y="155" text-anchor="middle" font-size="9" fill="{SLATE}">Molarity × Liters</text>

  <rect x="18" y="208" width="150" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="93" y="231" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Particles / Gas A</text>
  <text x="93" y="247" text-anchor="middle" font-size="9" fill="{SLATE}">Molecules or PV/RT</text>

  <!-- Center-Left: Moles of A -->
  <rect x="232" y="102" width="106" height="80" rx="10" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="285" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="{BLUE}">Moles</text>
  <text x="285" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">of A</text>

  <!-- Center-Right: Moles of B -->
  <rect x="394" y="102" width="106" height="80" rx="10" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="2.2"/>
  <text x="447" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="{GREEN}">Moles</text>
  <text x="447" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">of B</text>

  <!-- The Mole Bridge arrow -->
  <line x1="340" y1="142" x2="390" y2="142" stroke="{BLUE}" stroke-width="3.2" marker-end="url(#mbArrBlue)"/>
  <rect x="305" y="34" width="122" height="50" rx="8" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.4"/>
  <text x="366" y="54" text-anchor="middle" font-size="10.2" font-weight="700" fill="#92400e">MOLE BRIDGE</text>
  <text x="366" y="70" text-anchor="middle" font-size="9.2" fill="{INK}">Balanced coeff. b / a</text>
  <line x1="366" y1="84" x2="366" y2="134" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="3,2"/>

  <!-- Right outputs (Substance B) -->
  <rect x="556" y="24" width="146" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="629" y="47" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Mass of B (g)</text>
  <text x="629" y="63" text-anchor="middle" font-size="9" fill="{SLATE}">Theoretical yield</text>

  <rect x="556" y="116" width="146" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="629" y="139" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Solution B (L, M)</text>
  <text x="629" y="155" text-anchor="middle" font-size="9" fill="{SLATE}">n / M or n / V</text>

  <rect x="556" y="208" width="146" height="52" rx="8" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="629" y="231" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">Particles / Gas B</text>
  <text x="629" y="247" text-anchor="middle" font-size="9" fill="{SLATE}">n·Nₐ or nRT/P</text>

  <!-- Left arrows to Moles A -->
  <path d="M 168 50 L 230 120" fill="none" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="206" y="72" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">÷ M_A</text>

  <line x1="168" y1="142" x2="228" y2="142" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="198" y="134" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">M × V</text>

  <path d="M 168 234 L 230 164" fill="none" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="208" y="216" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">÷ Nₐ</text>

  <!-- Right arrows from Moles B -->
  <path d="M 500 120 L 553 52" fill="none" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="519" y="72" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">× M_B</text>

  <line x1="500" y1="142" x2="552" y2="142" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="526" y="134" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">÷ V or M</text>

  <path d="M 500 164 L 553 232" fill="none" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#mbArr)"/>
  <text x="518" y="216" text-anchor="middle" font-size="8.8" font-weight="700" fill="{SLATE}">× Nₐ</text>

  <!-- Bottom motto -->
  <text x="{W/2}" y="276" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">Rule #1 of Stoichiometry: Never cross directly from grams of A to grams of B — always cross through moles!</text>
</svg>"""
    save_svg("fig05_mole_bridge.svg", svg)


# ---------------------------------------------------------------------------
# Fig 06: Reaction Energy Coordinate Diagrams (matplotlib)
# ---------------------------------------------------------------------------
def make_fig06_energy_diagram() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.35), dpi=150)
    fig.subplots_adjust(wspace=0.25, left=0.08, right=0.98, top=0.86, bottom=0.16)

    x = np.linspace(0, 10, 400)
    # Smooth exothermic curve: baseline 5.5 -> peak 8.6 -> products 2.2
    def smooth_curve(x, y_start, y_end, peak_h, x0=5.0, w=1.45):
        step = y_start + (y_end - y_start) / (1.0 + np.exp(-(x - x0) / 0.65))
        bump = peak_h * np.exp(-0.5 * ((x - x0) / w) ** 2)
        return step + bump

    y_uncat = smooth_curve(x, 5.5, 2.2, 4.7, x0=4.8, w=1.35)
    y_cat = smooth_curve(x, 5.5, 2.2, 2.5, x0=4.8, w=1.35)

    ax1.plot(x, y_uncat, color=BLUE, lw=2.4, label="Uncatalyzed")
    ax1.plot(x, y_cat, color=GREEN, lw=2.2, ls="--", label="Catalyzed")
    ax1.hlines(5.5, 0.3, 4.8, color=SLATE, ls=":", lw=1.0)
    ax1.hlines(2.2, 5.5, 9.7, color=SLATE, ls=":", lw=1.0)

    peak_u = y_uncat.max()
    peak_c = y_cat.max()
    ax1.annotate("", xy=(4.15, peak_u), xytext=(4.15, 5.5),
                 arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.3))
    ax1.text(3.9, (peak_u + 5.5) / 2 + 0.15, "$E_a$", color=BLUE, fontsize=9.5, fontweight="bold", ha="right")

    ax1.annotate("", xy=(4.75, peak_c), xytext=(4.75, 5.5),
                 arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.3))
    ax1.text(4.95, 5.85, "$E_a$ (cat)", color=GREEN, fontsize=8.3, fontweight="bold", ha="left")

    ax1.annotate("", xy=(8.4, 2.2), xytext=(8.4, 5.5),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4))
    ax1.text(8.6, 3.85, "ΔH < 0\n(heat out)", color=RED, fontsize=8.5, fontweight="bold", ha="left", va="center")

    ax1.text(0.4, 4.85, "Reactants", fontsize=9, fontweight="bold", color=INK)
    ax1.text(7.2, 1.3, "Products", fontsize=9, fontweight="bold", color=INK)
    ax1.legend(loc="upper right", fontsize=8, frameon=True, edgecolor=BORDER)
    ax1.set_title("Exothermic + Effect of a Catalyst", fontsize=10.2, fontweight="bold", color=INK, pad=8)

    # Panel B: Endothermic
    y_endo = smooth_curve(x, 2.4, 6.0, 4.4, x0=5.0, w=1.4)
    ax2.plot(x, y_endo, color=RED, lw=2.4)
    ax2.hlines(2.4, 0.3, 5.2, color=SLATE, ls=":", lw=1.0)
    ax2.hlines(6.0, 5.4, 9.7, color=SLATE, ls=":", lw=1.0)

    peak_e = y_endo.max()
    ax2.annotate("", xy=(4.7, peak_e), xytext=(4.7, 2.4),
                 arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.3))
    ax2.text(4.35, 5.5, "$E_a$", color=BLUE, fontsize=9.5, fontweight="bold", ha="right")

    ax2.annotate("", xy=(8.3, 6.0), xytext=(8.3, 2.4),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4))
    ax2.text(8.5, 4.2, "ΔH > 0\n(heat in)", color=RED, fontsize=8.5, fontweight="bold", ha="left", va="center")

    ax2.text(1.2, 1.5, "Reactants", fontsize=9, fontweight="bold", color=INK)
    ax2.text(7.9, 6.45, "Products", fontsize=9, fontweight="bold", color=INK)
    ax2.text(5.0, peak_e + 0.35, "Transition state", fontsize=8.5, color=SLATE, ha="center", fontweight="bold")
    ax2.set_title("Endothermic Reaction", fontsize=10.2, fontweight="bold", color=INK, pad=8)

    for ax in (ax1, ax2):
        ax.set_xlim(0, 10.3)
        ax.set_ylim(0.5, 10.0)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("Reaction Progress →", fontsize=9.5, labelpad=6)
        ax.set_ylabel("Potential Energy →", fontsize=9.5, labelpad=4)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.savefig(OUT / "fig06_energy_diagram.svg", format="svg")
    plt.close(fig)
    print("wrote fig06_energy_diagram.svg")


# ---------------------------------------------------------------------------
# Fig 07: pH Scale & Red-Cabbage Anthocyanin Colors (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig07_ph_scale() -> None:
    W, H = 720, 265
    # Red cabbage anthocyanin realistic color progression from pH 0 to 14
    colors = [
        "#dc2626", "#e11d48", "#ec4899", "#db2777", "#c026d3",
        "#9333ea", "#7c3aed", "#6366f1", "#3b82f6", "#0ea5e9",
        "#14b8a6", "#10b981", "#84cc16", "#eab308", "#facc15"
    ]
    ox = 26
    bw = 44.5
    by = 98
    bh = 40

    bars = []
    for p in range(15):
        x = ox + p * bw
        bars.append(f'<rect x="{x:.1f}" y="{by}" width="{bw-2:.1f}" height="{bh}" rx="4" fill="{colors[p]}"/>')
        txt_col = INK if p >= 12 else "white"
        bars.append(f'<text x="{x + (bw-2)/2:.1f}" y="{by + 25}" text-anchor="middle" font-size="12" font-weight="700" fill="{txt_col}">{p}</text>')

    # Callout examples above and below (carefully staggered to prevent overlap)
    top_ex = [
        (1, "Stomach acid", "pH ~1.5"),
        (3, "Vinegar / Lemon", "pH 2.2–2.9"),
        (5, "Black coffee", "pH ~5.0"),
        (7, "Pure water", "pH 7.0"),
        (9, "Baking soda", "pH ~8.3"),
        (11, "Household ammonia", "pH ~11.5"),
        (13.2, "Oven cleaner", "pH ~13.5"),
    ]
    bot_ex = [
        (0.2, "Battery acid"),
        (2.0, "Cola / soda"),
        (5.7, "Milk / saliva"),
        (7.7, "Human blood"),
        (10.2, "Antacid (Mg(OH)₂)"),
        (12.2, "Bleach"),
    ]

    ann = []
    for p, label, sub in top_ex:
        cx = ox + p * bw + (bw - 2) / 2
        ann.append(f'<line x1="{cx:.1f}" y1="{by - 2}" x2="{cx:.1f}" y2="{by - 26}" stroke="{SLATE}" stroke-width="1.2"/>')
        ann.append(f'<circle cx="{cx:.1f}" cy="{by - 2}" r="2.5" fill="{INK}"/>')
        ann.append(f'<text x="{cx:.1f}" y="{by - 42}" text-anchor="middle" font-size="9.2" font-weight="700" fill="{INK}">{label}</text>')
        ann.append(f'<text x="{cx:.1f}" y="{by - 30}" text-anchor="middle" font-size="8.4" fill="{SLATE}">{sub}</text>')

    for p, label in bot_ex:
        cx = ox + p * bw + (bw - 2) / 2
        ann.append(f'<line x1="{cx:.1f}" y1="{by + bh + 2}" x2="{cx:.1f}" y2="{by + bh + 22}" stroke="{SLATE}" stroke-width="1.2"/>')
        ann.append(f'<circle cx="{cx:.1f}" cy="{by + bh + 2}" r="2.5" fill="{INK}"/>')
        ann.append(f'<text x="{cx:.1f}" y="{by + bh + 35}" text-anchor="middle" font-size="9.0" fill="{INK}">{label}</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  <text x="{W/2}" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">The pH Scale (Logarithmic: Each Step = 10× Change in [H⁺]) &amp; Red-Cabbage Indicator Colors</text>

  {''.join(bars)}
  {''.join(ann)}

  <!-- Bottom acidity/basicity bar -->
  <rect x="26" y="206" width="295" height="22" rx="5" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1"/>
  <text x="173" y="221" text-anchor="middle" font-size="9.8" font-weight="700" fill="{RED}">← More Acidic ([H⁺] &gt; [OH⁻])</text>

  <rect x="328" y="206" width="64" height="22" rx="5" fill="{PURPLE_SOFT}" stroke="{PURPLE}" stroke-width="1"/>
  <text x="360" y="221" text-anchor="middle" font-size="9.5" font-weight="700" fill="{PURPLE}">Neutral</text>

  <rect x="399" y="206" width="295" height="22" rx="5" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="1"/>
  <text x="546" y="221" text-anchor="middle" font-size="9.8" font-weight="700" fill="{GREEN}">More Basic / Alkaline ([OH⁻] &gt; [H⁺]) →</text>

  <text x="{W/2}" y="250" text-anchor="middle" font-size="9.3" fill="{SLATE}">Tile colors match red-cabbage anthocyanin extract: cherry-red (acid) → violet (neutral) → blue-teal (mild base) → green-yellow (strong base)</text>
</svg>"""
    save_svg("fig07_ph_scale.svg", svg)


# ---------------------------------------------------------------------------
# Fig 08: Strong Acid vs. Weak Acid Titration Curves (matplotlib, exact math)
# ---------------------------------------------------------------------------
def make_fig08_titration_curve() -> None:
    # 25.0 mL of 0.100 M acid titrated with 0.100 M NaOH
    Va = 25.0  # mL
    Ca = 0.100
    Cb = 0.100
    Kw = 1e-14
    Ka = 1.8e-5  # Acetic acid (pKa = 4.74)

    V_list = np.concatenate([
        np.linspace(0.0, 24.0, 120),
        np.linspace(24.05, 25.95, 200),
        np.linspace(26.0, 45.0, 100),
    ])

    def ph_strong(Vb):
        Vtot = Va + Vb
        # Solve charge balance: [H+] + [Na+] = [OH-] + [Cl-]
        # [H+] - Kw/[H+] = (Ca*Va - Cb*Vb)/Vtot
        diff = (Ca * Va - Cb * Vb) / Vtot
        H = 0.5 * (diff + np.sqrt(diff**2 + 4 * Kw))
        return -np.log10(H)

    def ph_weak(Vb):
        # Exact cubic charge balance for monoprotic weak acid + strong base:
        # [H+]^3 + (Ka + C_Na)[H+]^2 + (Ka*(C_Na - C_A) - Kw)[H+] - Ka*Kw = 0
        Vtot = Va + Vb
        C_A = Ca * Va / Vtot
        C_Na = Cb * Vb / Vtot
        coeffs = [1.0, Ka + C_Na, Ka * (C_Na - C_A) - Kw, -Ka * Kw]
        roots = np.roots(coeffs)
        real_pos = [r.real for r in roots if abs(r.imag) < 1e-12 and r.real > 0]
        return -np.log10(max(real_pos))

    pH_s = np.array([ph_strong(v) for v in V_list])
    pH_w = np.array([ph_weak(v) for v in V_list])

    fig, ax = plt.subplots(figsize=(6.8, 3.6), dpi=150)
    fig.subplots_adjust(left=0.10, right=0.97, top=0.90, bottom=0.16)

    # Shaded buffer region for weak acid (pKa +/- 1, roughly Vb from 3 to 22 mL)
    ax.axvspan(3.0, 22.0, color=AMBER_SOFT, alpha=0.85, zorder=0)
    ax.text(12.5, 2.85, "Buffer region\n(weak acid resists pH change)", ha="center",
            fontsize=8.5, color="#92400e", fontweight="bold")

    ax.plot(V_list, pH_s, color=BLUE, lw=2.3, label="Strong acid (0.10 M HCl)")
    ax.plot(V_list, pH_w, color=RED, lw=2.3, label="Weak acid (0.10 M CH₃COOH, pKₐ = 4.74)")

    # Key points
    eq_s = ph_strong(25.0)
    eq_w = ph_weak(25.0)
    half_w = ph_weak(12.5)

    ax.axvline(25.0, color=SLATE, ls=":", lw=1.2)
    ax.plot([25.0], [eq_s], "o", color=BLUE, ms=6.5, zorder=6)
    ax.plot([25.0], [eq_w], "o", color=RED, ms=6.5, zorder=6)
    ax.plot([12.5], [half_w], "s", color=AMBER, ms=6.0, zorder=6)

    ax.annotate("Equivalence point (weak):\npH = 8.72 (> 7!)",
                xy=(25.0, eq_w), xytext=(28.5, 9.6),
                fontsize=8.6, color=RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))
    ax.annotate("Equivalence point (strong):\npH = 7.00",
                xy=(25.0, eq_s), xytext=(28.5, 6.2),
                fontsize=8.6, color=BLUE, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2))
    ax.annotate("Half-equivalence (12.5 mL):\npH = pKₐ = 4.74",
                xy=(12.5, half_w), xytext=(2.2, 7.6),
                fontsize=8.6, color="#b45309", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2))

    ax.set_xlim(0, 45)
    ax.set_ylim(0, 14)
    ax.set_yticks(range(0, 15, 2))
    ax.grid(True, color=BORDER, lw=0.6, alpha=0.7)
    ax.set_xlabel("Volume of 0.100 M NaOH Added (mL)", fontsize=10, fontweight="bold")
    ax.set_ylabel("pH", fontsize=10, fontweight="bold")
    ax.set_title("Titration of 25.0 mL of 0.100 M Acid with 0.100 M NaOH", fontsize=10.5, fontweight="bold", color=INK, pad=8)
    ax.legend(loc="lower right", fontsize=8.8, frameon=True, edgecolor=BORDER, facecolor="white")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.savefig(OUT / "fig08_titration_curve.svg", format="svg")
    plt.close(fig)
    print("wrote fig08_titration_curve.svg")


# ---------------------------------------------------------------------------
# Fig 09: Zn/Cu Daniell Galvanic Cell (Pure SVG)
# ---------------------------------------------------------------------------
def make_fig09_galvanic_cell() -> None:
    W, H = 720, 355
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="font-family: Helvetica, Arial, sans-serif; background: #ffffff;">
  <defs>
    <marker id="eArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>
    </marker>
    <marker id="ionArrL" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>
    </marker>
    <marker id="ionArrR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>
    </marker>
  </defs>

  <!-- Wire & Voltmeter -->
  <path d="M 162 128 L 162 48 L 320 48" fill="none" stroke="{INK}" stroke-width="2.6"/>
  <path d="M 400 48 L 558 48 L 558 128" fill="none" stroke="{INK}" stroke-width="2.6"/>
  <circle cx="360" cy="48" r="28" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2.2"/>
  <text x="360" y="45" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">+1.10 V</text>
  <text x="360" y="60" text-anchor="middle" font-size="8.5" font-weight="700" fill="#92400e">Voltmeter</text>

  <!-- Electron flow arrows -->
  <line x1="205" y1="34" x2="292" y2="34" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#eArr)"/>
  <text x="248" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#b45309">e⁻ flow →</text>
  <line x1="428" y1="34" x2="515" y2="34" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#eArr)"/>
  <text x="472" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#b45309">e⁻ flow →</text>

  <!-- Left Beaker (Anode: Zn in ZnSO4) -->
  <rect x="74" y="182" width="196" height="106" rx="4" fill="#f1f5f9"/>
  <path d="M 72 146 L 72 288 Q 72 292 78 292 L 266 292 Q 272 292 272 288 L 272 146" fill="none" stroke="{SLATE}" stroke-width="2.4"/>
  <!-- Zn electrode -->
  <rect x="148" y="124" width="28" height="132" rx="3" fill="#94a3b8" stroke="{INK}" stroke-width="1.5"/>
  <text x="162" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="white">Zn</text>
  <text x="112" y="274" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE}">1.0 M ZnSO₄(aq)</text>
  <text x="108" y="218" text-anchor="middle" font-size="9.2" font-weight="700" fill="{RED}">Zn → Zn²⁺ + 2e⁻</text>

  <!-- Right Beaker (Cathode: Cu in CuSO4) -->
  <rect x="450" y="182" width="196" height="106" rx="4" fill="#dbeafe"/>
  <path d="M 448 146 L 448 288 Q 448 292 454 292 L 642 292 Q 648 292 648 288 L 648 146" fill="none" stroke="{SLATE}" stroke-width="2.4"/>
  <!-- Cu electrode -->
  <rect x="544" y="124" width="28" height="132" rx="3" fill="#c2410c" stroke="{INK}" stroke-width="1.5"/>
  <text x="558" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="white">Cu</text>
  <text x="606" y="274" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e40af">1.0 M CuSO₄(aq)</text>
  <text x="606" y="218" text-anchor="middle" font-size="9.2" font-weight="700" fill="{BLUE}">Cu²⁺ + 2e⁻ → Cu</text>

  <!-- Salt Bridge (inverted U-tube) -->
  <path d="M 232 232 L 232 132 Q 232 108 258 108 L 462 108 Q 488 108 488 132 L 488 232"
        fill="none" stroke="{BORDER}" stroke-width="22" stroke-linecap="round"/>
  <path d="M 232 232 L 232 132 Q 232 108 258 108 L 462 108 Q 488 108 488 132 L 488 232"
        fill="none" stroke="#fefce8" stroke-width="18" stroke-linecap="round"/>
  <text x="360" y="112" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">Salt Bridge (KNO₃ gel)</text>

  <!-- Ion migration labels in salt bridge -->
  <line x1="340" y1="130" x2="265" y2="130" stroke="{RED}" stroke-width="1.8" marker-end="url(#ionArrL)"/>
  <text x="302" y="144" text-anchor="middle" font-size="9.2" font-weight="700" fill="{RED}">NO₃⁻ (anions)</text>
  <line x1="380" y1="130" x2="455" y2="130" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#ionArrR)"/>
  <text x="418" y="144" text-anchor="middle" font-size="9.2" font-weight="700" fill="{BLUE}">K⁺ (cations)</text>

  <!-- Anode / Cathode Header Badges -->
  <rect x="44" y="64" width="102" height="44" rx="7" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1.3"/>
  <text x="95" y="83" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}">ANODE (−)</text>
  <text x="95" y="99" text-anchor="middle" font-size="9" fill="{INK}">Oxidation (loses e⁻)</text>

  <rect x="574" y="64" width="104" height="44" rx="7" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1.3"/>
  <text x="626" y="83" text-anchor="middle" font-size="10.5" font-weight="700" fill="{BLUE}">CATHODE (+)</text>
  <text x="626" y="99" text-anchor="middle" font-size="9" fill="{INK}">Reduction (gains e⁻)</text>

  <!-- Footer overall reaction -->
  <rect x="64" y="308" width="592" height="34" rx="7" fill="{SURFACE}" stroke="{BORDER}"/>
  <text x="360" y="329" text-anchor="middle" font-size="10.2" font-weight="700" fill="{INK}">Overall: Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)    |    E°cell = (+0.34 V) − (−0.76 V) = +1.10 V</text>
</svg>"""
    save_svg("fig09_galvanic_cell.svg", svg)


# ---------------------------------------------------------------------------
# Fig 10: Solubility vs. Temperature Curves (matplotlib, real literature data)
# ---------------------------------------------------------------------------
def make_fig10_solubility_curves() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.4), dpi=150, gridspec_kw={"width_ratios": [1.55, 1.0]})
    fig.subplots_adjust(wspace=0.30, left=0.10, right=0.97, top=0.87, bottom=0.17)

    # Real solubility data in g solute per 100 g H2O
    T = np.array([0, 20, 40, 60, 80, 100])
    sucrose = np.array([179, 204, 238, 287, 362, 487])
    kno3 = np.array([13.3, 31.6, 63.9, 110, 169, 246])
    nacl = np.array([35.7, 36.0, 36.6, 37.3, 38.4, 39.2])

    ax1.plot(T, sucrose, "o-", color=RED, lw=2.3, ms=4.5, label="Sucrose (table sugar)")
    ax1.plot(T, kno3, "s-", color=BLUE, lw=2.2, ms=4.5, label="KNO₃ (potassium nitrate)")
    ax1.plot(T, nacl, "^-", color=GREEN, lw=2.2, ms=4.8, label="NaCl (table salt)")

    ax1.annotate("Supersaturated\nwhen cooled!", xy=(42, 260), xytext=(28, 325),
                 fontsize=8.4, color=RED, fontweight="bold", ha="center",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))
    ax1.text(72, 62, "Nearly flat!", fontsize=8.4, color=GREEN, fontweight="bold")

    ax1.set_xlim(0, 102)
    ax1.set_ylim(0, 520)
    ax1.set_xlabel("Temperature (°C)", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Solubility (g / 100 g H₂O)", fontsize=9.5, fontweight="bold")
    ax1.set_title("Solids in Water (Usually Rise with T)", fontsize=10, fontweight="bold", color=INK, pad=8)
    ax1.grid(True, color=BORDER, lw=0.6, alpha=0.7)
    ax1.legend(loc="upper left", fontsize=8.2, frameon=True, edgecolor=BORDER, facecolor="white")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: Gas solubility in water (CO2 at 1 atm, g per 100 g H2O) — decreases with T!
    T_g = np.array([0, 10, 20, 30, 40, 50, 60])
    co2 = np.array([0.335, 0.232, 0.169, 0.126, 0.097, 0.076, 0.058])
    ax2.plot(T_g, co2, "o-", color=PURPLE, lw=2.4, ms=4.8, label="CO₂ gas (1 atm)")
    ax2.fill_between(T_g, co2, color=PURPLE_SOFT, alpha=0.6)
    ax2.annotate("Warm soda\ngoes flat fast!", xy=(35, 0.11), xytext=(22, 0.24),
                 fontsize=8.5, color=PURPLE, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.1))

    ax2.set_xlim(0, 62)
    ax2.set_ylim(0, 0.37)
    ax2.set_xlabel("Temperature (°C)", fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("CO₂ (g / 100 g H₂O)", fontsize=9.5, fontweight="bold")
    ax2.set_title("Gases in Water (Fall with T)", fontsize=10, fontweight="bold", color=INK, pad=8)
    ax2.grid(True, color=BORDER, lw=0.6, alpha=0.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.savefig(OUT / "fig10_solubility_curves.svg", format="svg")
    plt.close(fig)
    print("wrote fig10_solubility_curves.svg")


if __name__ == "__main__":
    make_fig01_phase_diagram()
    make_fig02_periodic_trends()
    make_fig03_bonding_spectrum()
    make_fig04_vsepr_shapes()
    make_fig05_mole_bridge()
    make_fig06_energy_diagram()
    make_fig07_ph_scale()
    make_fig08_titration_curve()
    make_fig09_galvanic_cell()
    make_fig10_solubility_curves()
    print("All 10 SVG figures generated.")
