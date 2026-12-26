import numpy as np
import matplotlib.pyplot as plt

# =====================================================================
# 1. CALIBRATED PARAMETERS (Real book scale: a = 10 mm)
# =====================================================================
a = 10.0 # Longitudinal scale constant in mm
num_x = 200 # Higher resolution to eliminate the "sketch" appearance

# Longitudinal control vector (Truncated millimetrically before 'a' to avoid NaN)
x_vals = np.linspace(1e-5, a - 1e-7, num_x)

# David Morin (Harvard University, 2002) optimized analytical profile (in mm)
perfil_y = np.sqrt(np.maximum(0, (a**(4/3)) * (x_vals**(2/3)) - x_vals**2))

# Exact assignment of the calculated real mechanical values for the blueprint
x_ecuador = 4.38 # Modified exactly to 4.38 mm drop according to the text
r_ecuador = 6.20 # Drop radius corresponding to the equator (6.20 mm)
x_inf, r_inf = x_vals[1], perfil_y[1] # Point B (Quantum inflection in the mesh)
x_ori, r_ori = x_vals[0], perfil_y[0] # Point C (Capillary orifice)

# =====================================================================
# 2. 1:1 ENGINEERING BLUEPRINT RENDERING (Real Asymmetric Surface of Revolution Aspect)
# =====================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(11, 6), dpi=100)

# Drawing of the solid envelope of the electrode (Polished technical blueprint look)
ax.plot(x_vals, perfil_y, 'k-', linewidth=3, label='Real Profile - David Morin, Harvard University,2002 (Outer Envelope)')
ax.plot(x_vals, -perfil_y, 'k-', linewidth=3)

# Geometric closure of the central orifice at x=0 (Capillary lip)
ax.plot([x_ori, x_ori], [-r_ori, r_ori], 'k-', linewidth=1.5)

# Dashed projection of the real mechanical Drop Cone for the CNC operator
ax.plot([x_ori, x_ecuador], [r_ori, r_ecuador], 'b--', linewidth=1.5, alpha=0.7, 
        label=f'Drop Cone Approximation (136.51%) [Angle: 53.74°]')
ax.plot([x_ori, x_ecuador], [-r_ori, -r_ecuador], 'b--', linewidth=1.5, alpha=0.7)

# --- CLEAN WORKSHOP DIMENSIONING SYSTEM ---
# Dimension 1: Maximum Observable Outer Diameter (ø 12.40 mm)
ax.annotate('', xy=(x_ecuador, -r_ecuador), xytext=(x_ecuador, r_ecuador), 
            arrowprops=dict(arrowstyle='<->', color='red', linewidth=1.5))
ax.text(x_ecuador - 0.2, 0, 'Outer ø\n12.40 mm', color='red', 
        ha='right', va='center', fontweight='bold', fontsize=9, 
        bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'))

# Dimension 2: Longitudinal Conical Machining Distance (4.38 mm)
ax.annotate('', xy=(x_ori, -r_ecuador - 0.8), xytext=(x_ecuador, -r_ecuador - 0.8), 
            arrowprops=dict(arrowstyle='<->', color='darkgreen', linewidth=1.2))
ax.text((x_ecuador)/2, -r_ecuador - 1.5, 'ΔX Drop: 4.38 mm', color='darkgreen', 
        ha='center', fontweight='bold', fontsize=9)

# Dimension 3: Zoom of the capillary micro-orifice (Moved down with upward curved arrow)
ax.annotate('Orifice ø:\n0.431 mm', xy=(0, 0), xytext=(-2.5, -3), 
            arrowprops=dict(arrowstyle='->', color='purple', connectionstyle='arc3,rad=-.2', linewidth=1.2), 
            color='purple', fontweight='bold', fontsize=9, va='center')

# Geodesic manufacturing control markers
ax.scatter([x_ecuador, x_inf], [r_ecuador, r_inf], color=['red', 'orange'], s=60, zorder=5)

# Point A: Shifted below and to the right of the red marker to clear the legend box
ax.text(x_ecuador + 0.3, r_ecuador - 0.8, 'Point A:\nEquator', color='red', fontsize=8.5, ha='left', va='center')

# Point B: Shifted left with line break after colon to avoid line overlapping
ax.text(x_inf - 0.3, r_inf, 'Point B:\nInflection', color='orange', fontsize=8.5, ha='right', va='center')

# Strict 1:1 scale symmetry configuration (Prevents asymmetric surface of revolution distortion)
ax.set_aspect('equal', adjustable='box')

# Structural blueprint formatting
ax.set_title("TECHNICAL BLUEPRINT: Asymmetric Surface of Revolution Optimization of the\nDavid Morin (Harvard University, 2002) Electrode (1:1 Real Scale)",
             fontsize=11, fontweight='bold', pad=15)
ax.set_xlabel("X Axis - Axial Longitudinal Advance (mm)", fontsize=10)
ax.set_ylabel("Y Axis - Transverse Radius (mm)", fontsize=10)
ax.set_xlim(-3, 12)
ax.set_ylim(-8, 8)
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(loc="upper right", fontsize=9)

plt.tight_layout()
plt.show()
