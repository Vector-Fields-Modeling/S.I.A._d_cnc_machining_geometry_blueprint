# Morin Asymmetric Electrode — CNC Machining & Geometric Blueprint

This component implements the algorithmic definition and computational blueprint generation for the **Morin optimized electrode geometry** calibrated for CNC machining operations. It maps out the exact asymmetric surface of revolution transverse profile metrics, solid mechanical envelopes, and dimensioning coordinates required for high-precision workshop manufacturing.

## 📊 Visual Output

The script renders a high-resolution 1:1 engineering blueprint containing the following key structural details:
* **Real Electrode Envelope (1:1 Scale):** A symmetric cross-sectional view of the asymmetric surface of revolution profile tracking the analytical function bounds up to the maximum diameter station.
* **Workshop Dimensioning System:** Real-time generation of tolerance indicators including the maximum outer diameter ($\(\varnothing\)$ 12.40 mm), total longitudinal cutting depth ($\(\Delta X\)$ Drop: 4.38 mm), and the capillary micro-orifice expansion ($\(\varnothing\)$ 0.431 mm) at the focal core.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates the boundary curve coordinates via the exact variational asymmetric surface of revolution equation:
  $\[r_{\text{transverse}} = \sqrt{a^{4/3} \cdot x^{2/3} - x^2}\]$
  safeguarding the mesh grid spacing near the origin to eliminate mathematical singularities or NaN anomalies.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs precise 2D vector annotations and aspect-ratio locking (`ax.set_aspect('equal')`) to ensure the visual rendering acts as an authentic dimensional reference for the lathe operator.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
 ```bash
 pip install numpy matplotlib
 ```

2. Run the computational blueprint script:
 ```bash
 python cnc_machining_geometry_blueprint.py
 ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
