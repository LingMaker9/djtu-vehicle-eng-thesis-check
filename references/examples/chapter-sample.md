# Chapter 3 Methodology

## 3.1 Overview

This chapter describes the Finite Element Method (FEM) model used to evaluate the
structural integrity of the bogie frame under the load cases defined in TB/T 2368-2015.
All simulations were performed using ANSYS Mechanical R2023.

## 3.2 Geometry and Meshing

The bogie frame geometry was imported from the CAD assembly provided by the manufacturer.
The model was simplified by removing bolt holes smaller than 8 mm in diameter, which have
negligible effect on global stiffness.

![bogie_mesh.png]
**Figure 3.1** — FEM mesh of the bogie frame: 487 230 elements, element size 5–20 mm.

The mesh was created using a combination of hexahedral and tetrahedral elements.
Weld zones in the Heat-Affected Zone (HAZ) were assigned reduced material properties
following the guidelines in Section 4.3.

## 3.3 Material Properties

The frame is fabricated from Q345B structural steel. The material properties used in
all simulations are listed in Table 3.1.

**Table 3.1** — Material properties of Q345B steel used in the FEM model.

| Property | Symbol | Value | Unit |
|----------|--------|-------|------|
| Young's Modulus | E | 206 | GPa |
| Poisson's Ratio | ν | 0.30 | — |
| Yield Strength | σ_y | 345 | MPa |
| Ultimate Tensile Strength | UTS | 470 | MPa |
| Density | ρ | 7 850 | kg/m³ |

## 3.4 Boundary Conditions and Load Cases

Four load cases were applied in accordance with EN 13749 Section 7.2:

1. **Vertical static load** — carbody weight plus 1.15 dynamic amplification factor.
2. **Lateral force** — 10 % of vertical load applied to the side sill.
3. **Longitudinal braking** — 0.15g deceleration applied at the axle boxes.
4. **Twist** — one diagonal lifted by 5 mm to simulate track twist.

Equations of equilibrium were solved using an implicit static solver. Convergence was
achieved when residual forces fell below 0.1 % of applied load.

The critical stress concentration factor was calculated as:

K_t = σ_max / σ_nom    (3.1)

where σ_max is the peak von Mises stress and σ_nom is the nominal stress at the
cross-section of interest [1].

## 3.5 Validation

The model was validated against physical strain-gauge measurements from reference [2].
Predicted strains agreed with measured values within ±8 % across all six gauge locations,
which is within the accepted tolerance for this class of model.

## References

[1] Peterson R E. *Stress Concentration Factors*. John Wiley & Sons, 1974.
[2] Zhang L, Wang H, Liu J. Structural analysis of high-speed bogie frames under combined
    load cases. *Journal of Rail and Rapid Transit*, 2022, 236(4): 412–425.
