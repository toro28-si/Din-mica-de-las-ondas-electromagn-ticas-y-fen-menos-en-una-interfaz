import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================================
# PARÁMETROS FÍSICOS GLOBALES
# ==========================================
A = 1.0          
k = 2 * np.pi    
omega = 4 * np.pi 
v_teorica = omega / k  # v = 2.0 u/s

tiempo_total = 4.0  
fps = 60            
frames = int(tiempo_total * fps)
t_array = np.linspace(0, tiempo_total, frames)

# ==========================================
# ANIMACIÓN 1: ONDA UNIDIMENSIONAL (1D)
# ==========================================
print("Abriendo Animación 1D... (Cierra la ventana para continuar a la 2D)")

fig1, ax1 = plt.subplots(figsize=(7, 4.5))
fig1.canvas.manager.set_window_title('Onda Viajera 1D')

x_1d = np.linspace(0, 4, 300)
onda_1d, = ax1.plot([], [], lw=2.5, color='royalblue', label=r'$E(x,t) = A\cos(kx - \omega t)$')
ref_1d, = ax1.plot([], [], 'ro', markersize=8, label='Punto de Fase Constante') 

ax1.set_xlim(0, 4)
ax1.set_ylim(-1.2, 1.2)
ax1.set_title(f'1D: Avance en X ($v = {v_teorica:.1f}$ u/s)')
ax1.set_xlabel('Posición X')
ax1.set_ylabel('Amplitud')
ax1.grid(True, alpha=0.3)
ax1.legend(loc='upper right', fontsize=8)
time_text1 = ax1.text(0.05, 0.05, '', transform=ax1.transAxes, fontsize=10, fontweight='bold')

def update_1d(frame):
    t = t_array[frame]
    time_text1.set_text(f'Tiempo: {t:.2f} s')
    onda_1d.set_data(x_1d, A * np.cos(k * x_1d - omega * t))
    
    x_ref = (v_teorica * t) % 4
    ref_1d.set_data([x_ref], [A])
    return onda_1d, ref_1d, time_text1

ani1 = FuncAnimation(fig1, update_1d, frames=frames, interval=1000/fps, blit=True)
plt.tight_layout()
plt.show()  # Bloquea el código aquí hasta que se cierre esta ventana

# ==========================================
# ANIMACIÓN 2: ONDA BIDIMENSIONAL (2D)
# ==========================================
print("Abriendo Animación 2D... (Cierra la ventana para continuar a la 3D)")

fig2, ax2 = plt.subplots(figsize=(7, 4.5))
fig2.canvas.manager.set_window_title('Onda Viajera 2D')

x_2d = np.linspace(0, 4, 150)
y_2d = np.linspace(0, 4, 150)
X2, Y2 = np.meshgrid(x_2d, y_2d)

im = ax2.imshow(np.zeros_like(X2), extent=[0, 4, 0, 4], origin='lower', cmap='RdBu_r', vmin=-A, vmax=A)
ax2.set_title('2D: Frentes de Onda Planos (Avance en X)')
ax2.set_xlabel('Posición X')
ax2.set_ylabel('Posición Y')
time_text2 = ax2.text(0.05, 0.92, '', transform=ax2.transAxes, fontsize=10, color='white', fontweight='bold')
# --- Dentro de la configuración de la Ventana 2D ---
# Añadimos una línea vertical que marcará el frente de onda teórico
linea_ref_2d = ax2.axvline(x=0, color='lime', linestyle='--', lw=2.5, label='Frente de Fase Teórico')
ax2.legend(loc='upper right')

# --- Modificación en la función update_2d(frame) ---
def update_2d(frame):
    t = t_array[frame]
    time_text2.set_text(f'Tiempo: {t:.2f} s')
    
    # Onda viajera
    z_vals_2d = A * np.cos(k * X2 - omega * t)
    im.set_data(z_vals_2d)
    
    # VERIFICACIÓN: Mover la línea verde a velocidad constante v = 2.0 u/s
    # Usamos el residuo % 4 para que reinicie al llegar al borde derecho
    x_teorico = (v_teorica * t) % 4
    linea_ref_2d.set_xdata([x_teorico, x_teorico])
    
    return [im, time_text2, linea_ref_2d]

ani2 = FuncAnimation(fig2, update_2d, frames=frames, interval=1000/fps, blit=True)
plt.tight_layout()
plt.show()  # Bloquea el código aquí hasta que se cierre esta ventana

# ==========================================
# CONFIGURACIÓN DE LA FIGURA 2D RADIAL
# ==========================================
print("Abriendo Animación 2D Radial con Verificación Cinemática...")

fig, ax = plt.subplots(figsize=(7, 6))
fig.canvas.manager.set_window_title('Onda 2D Radial - Verificación de Fase')

# Creamos el plano centrado en (0,0) desde -4 hasta 4
x = np.linspace(-4, 4, 250)
y = np.linspace(-4, 4, 250)
X, Y = np.meshgrid(x, y)

# Calculamos la distancia radial 'R' de cada punto al origen
R = np.sqrt(X**2 + Y**2)

# Inicializamos el gráfico de densidad (mapa de color 'ocean')
im = ax.imshow(np.zeros_like(X), extent=[-4, 4, -4, 4], origin='lower', cmap='ocean', vmin=-A, vmax=A)

# ------------------------------------------------------------------
# VERIFICACIÓN: Añadimos un círculo de referencia que se expandirá
# ------------------------------------------------------------------
# Creamos un dibujo de un círculo centrado en (0,0) con radio inicial 0
circulo_ref = plt.Circle((0, 0), radius=0, color='crimson', fill=False, linestyle='--', lw=2.5, label='Frente de Fase Teórico ($r = v \\cdot t$)')
ax.add_patch(circulo_ref)

# Movimos la leyenda a la esquina superior derecha para dejar libre el tiempo
ax.legend(loc='upper right')

ax.set_title('2D Radial: Verificación de Velocidad de Fase', fontsize=12, fontweight='bold')
ax.set_xlabel('Posición X')
ax.set_ylabel('Posición Y')

time_text = ax.text(0.05, 0.93, '', transform=ax.transAxes, fontsize=10, color='white', fontweight='bold')

# ==========================================
# FUNCIÓN DE ANIMACIÓN
# ==========================================
def update_radial(frame):
    t = t_array[frame]
    time_text.set_text(f'Tiempo: {t:.2f} s')
    
    # Ecuación de la onda de agua con atenuación geométrica
    z_vals = (A / (R + 0.5)) * np.cos(k * R - omega * t)
    im.set_data(z_vals)
    
    # VERIFICACIÓN: Calculamos el radio teórico que debería alcanzar la fase en el tiempo 't'
    # Usamos el operador residuo % 4 para que cuando el círculo llegue al borde del mapa (radio = 4), 
    # vuelva a nacer en el centro de manera infinita.
    r_teorico = (v_teorica * t) % 4
    circulo_ref.set_radius(r_teorico)
    
    return [im, time_text, circulo_ref]

ani = FuncAnimation(fig, update_radial, frames=frames, interval=1000/fps, blit=True)
plt.tight_layout()
plt.show()

# ==========================================
# PARÁMETROS FÍSICOS DE LA ONDA EM
# ==========================================
E0 = 1.0          
k = 2 * np.pi     
omega = 4 * np.pi 
v_teorica = omega / k # v = 2.0 u/s

tiempo_total = 4.0  
fps = 60            
frames = int(tiempo_total * fps)
t_array = np.linspace(0, tiempo_total, frames)

# ==========================================
# CONFIGURACIÓN DE LA FIGURA 3D DETALLADA
# ==========================================
print("Abriendo Animación 3D Detallada de Onda Electromagnética...")

fig = plt.figure(figsize=(9, 7))
fig.canvas.manager.set_window_title('Onda Electromagnética 3D (Campos E y B)')
ax = fig.add_subplot(111, projection='3d')

# Eje de propagación (X)
x = np.linspace(0, 4, 100)

# Inicializamos las líneas que dibujarán los perfiles de onda
line_E, = ax.plot([], [], [], color='royalblue', lw=2, label='Campo Eléctrico (E) en Y')
line_B, = ax.plot([], [], [], color='crimson', lw=2, label='Campo Magnético (B) en Z')

# Línea del eje central
ax.plot([0, 4], [0, 0], [0, 0], color='black', linestyle='--', alpha=0.5)

# Añadimos la esfera dorada
ref_3d, = ax.plot([], [], [], 'ko', markersize=10, markerfacecolor='gold', zorder=10, label='Fase Constante ($v=\\omega/k$)')

# Configuración de límites del espacio 3D
ax.set_xlim(0, 4)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(-1.5, 1.5)

# Etiquetas y vistas
ax.set_title('Onda EM 3D: Vectores de Campo Acoplados\nPropagación hacia la derecha (Eje X)', fontsize=12, fontweight='bold')
ax.set_xlabel('Eje de Propagación X')
ax.set_ylabel('Eje Campo Eléctrico Y')
ax.set_zlabel('Eje Campo Magnético Z')

# AJUSTE AQUÍ: Movimos la leyenda a la esquina superior derecha para no estorbar al tiempo
ax.legend(loc='upper right')

# Ajustamos el ángulo de la cámara
ax.view_init(elev=25, azim=-45)

# El tiempo se queda en la esquina superior izquierda de forma visible
time_text = ax.text2D(0.05, 0.95, '', transform=ax.transAxes, fontsize=11, fontweight='bold')

# ==========================================
# FUNCIÓN DE ANIMACIÓN (RÁPIDA Y FLUIDA)
# ==========================================
def update_em(frame):
    t = t_array[frame]
    time_text.set_text(f'Tiempo: {t:.2f} s')
    
    fase = k * x - omega * t
    val_E_y = E0 * np.cos(fase)
    val_B_z = E0 * np.cos(fase)
    
    line_E.set_data(x, val_E_y)
    line_E.set_3d_properties(np.zeros_like(x))
    
    line_B.set_data(x, np.zeros_like(x))
    line_B.set_3d_properties(val_B_z)
    
    # VERIFICACIÓN
    x_ref = (v_teorica * t) % 4
    y_ref = E0 * np.cos(k * x_ref - omega * t)
    z_ref = 0 
    
    ref_3d.set_data([x_ref], [y_ref])
    ref_3d.set_3d_properties([z_ref])
    
    return line_E, line_B, ref_3d, time_text

ani = FuncAnimation(fig, update_em, frames=frames, interval=1000/fps, blit=False)
plt.tight_layout()
plt.show()

print("Simulación terminada.")