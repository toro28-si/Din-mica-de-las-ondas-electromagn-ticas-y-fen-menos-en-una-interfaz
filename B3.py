import numpy as np
import matplotlib.pyplot as plt

def angulo_transmision(n1, n2, theta_i):
    sin_theta_t = (n1 / n2) * np.sin(theta_i)
    sin_theta_t = np.clip(sin_theta_t, -1, 1)
    return np.arcsin(sin_theta_t)

def fresnel(n1, n2, theta_i):
    theta_t = angulo_transmision(n1, n2, theta_i)
    
    r_s = (n1 * np.cos(theta_i) - n2 * np.cos(theta_t)) / (n1 * np.cos(theta_i) + n2 * np.cos(theta_t))
    r_p = (n2 * np.cos(theta_i) - n1 * np.cos(theta_t)) / (n2 * np.cos(theta_i) + n1 * np.cos(theta_t))
    
    R_s = r_s**2
    R_p = r_p**2
    
    t_s = 2 * n1 * np.cos(theta_i) / (n1 * np.cos(theta_i) + n2 * np.cos(theta_t))
    t_p = 2 * n1 * np.cos(theta_i) / (n2 * np.cos(theta_i) + n1 * np.cos(theta_t))
    
    factor = (n2 * np.cos(theta_t)) / (n1 * np.cos(theta_i))
    T_s = factor * t_s**2
    T_p = factor * t_p**2
    
    return R_s, R_p, T_s, T_p, theta_t

# ==========================================
# CASO 1: AIRE → VIDRIO (n1=1, n2=1.5)
# ==========================================
theta_deg = np.linspace(0, 90, 901)
theta_rad = np.radians(theta_deg)

R_s1, R_p1, T_s1, T_p1, _ = fresnel(1.0, 1.5, theta_rad)

plt.figure(figsize=(10, 6))
plt.plot(theta_deg, R_s1, 'b-', lw=2, label='$R_s$ (perpendicular)')
plt.plot(theta_deg, R_p1, 'r-', lw=2, label='$R_p$ (paralela)')
plt.plot(theta_deg, T_s1, 'b--', lw=2, label='$T_s$')
plt.plot(theta_deg, T_p1, 'r--', lw=2, label='$T_p$')

theta_B = np.degrees(np.arctan(1.5/1.0))
plt.axvline(theta_B, color='g', linestyle=':', lw=1.5, label=f'Ángulo de Brewster ({theta_B:.1f}°)')

plt.xlabel('Ángulo de incidencia θᵢ (grados)')
plt.ylabel('Reflectancia / Transmitancia')
plt.title('Coeficientes de Fresnel: Aire (n₁=1.0) → Vidrio (n₂=1.5)')
plt.legend(loc='upper right')
plt.grid(True, alpha=0.3)
plt.ylim(0, 1)
plt.xlim(0, 90)
plt.tight_layout()
plt.savefig('fresnel_aire_vidrio.png', dpi=150)
plt.show()

# ==========================================
# CASO 2: VIDRIO → AIRE (n1=1.5, n2=1.0)
# ==========================================
theta_deg2 = np.linspace(0, 91, 1000)
theta_rad2 = np.radians(theta_deg2)

R_s2, R_p2, T_s2, T_p2, _ = fresnel(1.5, 1.0, theta_rad2)

plt.figure(figsize=(10, 6))
plt.plot(theta_deg2, R_s2, 'b-', lw=2, label='$R_s$ (perpendicular)')
plt.plot(theta_deg2, R_p2, 'r-', lw=2, label='$R_p$ (paralela)')
plt.plot(theta_deg2, T_s2, 'b--', lw=2, label='$T_s$')
plt.plot(theta_deg2, T_p2, 'r--', lw=2, label='$T_p$')

theta_c = np.degrees(np.arcsin(1.0/1.5))
plt.axvline(theta_c, color='purple', linestyle='--', lw=2, label=f'Ángulo crítico θc = {theta_c:.1f}°')

plt.xlabel('Ángulo de incidencia θᵢ (grados)')
plt.ylabel('Reflectancia / Transmitancia')
plt.title('Coeficientes de Fresnel: Vidrio (n₁=1.5) → Aire (n₂=1.0)')
plt.legend(loc='upper left')
plt.grid(True, alpha=0.3)
plt.ylim(0, 1)
plt.xlim(0, 91)
plt.tight_layout()
plt.savefig('fresnel_vidrio_aire.png', dpi=150)
plt.show()

print(f"Ángulo de Brewster (Aire→Vidrio): {np.degrees(np.arctan(1.5/1.0)):.2f}°")
print(f"Ángulo crítico (Vidrio→Aire): {np.degrees(np.arcsin(1.0/1.5)):.2f}°")