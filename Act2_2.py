import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import warnings
warnings.filterwarnings('ignore')

# ==========================================
# CONFIGURACIÓN GLOBAL
# ==========================================
class OndaConfig:
    def __init__(self):
        self.A = 1.0
        self.k = 2 * np.pi  # λ = 1 m
        self.omega = 4 * np.pi
        self.v_teorica = self.omega / self.k  # = 2.0 m/s
        self.tiempo_total = 2.0
        self.fps = 60
        self.frames = int(self.tiempo_total * self.fps)
        self.t_array = np.linspace(0, self.tiempo_total, self.frames)
        
config = OndaConfig()

# ==========================================
# VENTANA 1: SOLO ONDA VIAJERA HACIA LA DERECHA
# ==========================================
def ventana_onda_derecha():
    print("\n" + "="*60)
    print("📺 VENTANA 1: Onda viajera hacia la DERECHA")
    print("="*60)
    print(f"Ecuación: E₁(x,t) = A·cos(kx - ωt)")
    print(f"Velocidad de fase: v = {config.v_teorica} m/s → hacia la DERECHA")
    print("✓ Cierra esta ventana para ver la siguiente...\n")
    
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.canvas.manager.set_window_title('VENTANA 1 - Onda Viajera hacia la DERECHA →')
    
    x = np.linspace(0, 2, 1000)
    kx = config.k * x
    
    onda, = ax.plot(x, np.zeros_like(x), 'b-', linewidth=2.5)
    punto, = ax.plot([], [], 'ro', markersize=10, label='Punto de fase constante')
    
    ax.set_xlim(0, 2)
    ax.set_ylim(-1.5, 1.5)
    ax.set_xlabel('Posición X (m)', fontsize=12)
    ax.set_ylabel('Amplitud (u.a.)', fontsize=12)
    ax.set_title('VENTANA 1: ONDA VIAJERA → DERECHA\nE₁(x,t) = A·cos(kx - ωt)', 
                 fontsize=12, fontweight='bold', color='blue')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right')
    ax.axhline(y=0, color='k', linestyle='-', alpha=0.2)
    
    time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, 
                        fontsize=11, fontweight='bold',
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    def update(frame):
        t = config.t_array[frame]
        E1 = config.A * np.cos(kx - config.omega * t)
        onda.set_ydata(E1)
        
        # Punto que sigue la fase (x = v·t)
        x_fase = (config.v_teorica * t) % 2
        idx = np.argmin(np.abs(x - x_fase))
        punto.set_data([x_fase], [E1[idx]])
        
        time_text.set_text(f't = {t:.2f} s | El pulso se mueve a v = {config.v_teorica} m/s')
        
        return onda, punto, time_text
    
    ani = FuncAnimation(fig, update, frames=config.frames, 
                       interval=1000/config.fps, blit=True)
    plt.tight_layout()
    plt.show()

# ==========================================
# VENTANA 2: SOLO ONDA VIAJERA HACIA LA IZQUIERDA
# ==========================================
def ventana_onda_izquierda():
    print("\n" + "="*60)
    print("📺 VENTANA 2: Onda viajera hacia la IZQUIERDA")
    print("="*60)
    print(f"Ecuación: E₂(x,t) = A·cos(kx + ωt)")
    print(f"Velocidad de fase: v = {config.v_teorica} m/s → hacia la IZQUIERDA")
    print("✓ Cierra esta ventana para ver la superposición...\n")
    
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.canvas.manager.set_window_title('VENTANA 2 - Onda Viajera hacia la IZQUIERDA ←')
    
    x = np.linspace(0, 2, 1000)
    kx = config.k * x
    
    onda, = ax.plot(x, np.zeros_like(x), 'r-', linewidth=2.5)
    punto, = ax.plot([], [], 'ro', markersize=10, label='Punto de fase constante')
    
    ax.set_xlim(0, 2)
    ax.set_ylim(-1.5, 1.5)
    ax.set_xlabel('Posición X (m)', fontsize=12)
    ax.set_ylabel('Amplitud (u.a.)', fontsize=12)
    ax.set_title('VENTANA 2: ONDA VIAJERA ← IZQUIERDA\nE₂(x,t) = A·cos(kx + ωt)', 
                 fontsize=12, fontweight='bold', color='red')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right')
    ax.axhline(y=0, color='k', linestyle='-', alpha=0.2)
    
    time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, 
                        fontsize=11, fontweight='bold',
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    def update(frame):
        t = config.t_array[frame]
        # Para onda hacia izquierda: kx + ωt
        E2 = config.A * np.cos(kx + config.omega * t)
        onda.set_ydata(E2)
        
        # Punto que sigue la fase (x = -v·t + constante)
        x_fase = (2 - config.v_teorica * t) % 2
        idx = np.argmin(np.abs(x - x_fase))
        punto.set_data([x_fase], [E2[idx]])
        
        time_text.set_text(f't = {t:.2f} s | El pulso se mueve a v = {config.v_teorica} m/s')
        
        return onda, punto, time_text
    
    ani = FuncAnimation(fig, update, frames=config.frames, 
                       interval=1000/config.fps, blit=True)
    plt.tight_layout()
    plt.show()

# ==========================================
# VENTANA 3: ONDA ESTACIONARIA - LEYENDA MOVIDA MÁS ABAJO
# ==========================================
def ventana_onda_estacionaria():
    print("\n" + "="*60)
    print("📺 VENTANA 3: ONDA ESTACIONARIA (Superposición)")
    print("="*60)
    print(f"Ecuación: E_R(x,t) = E₁ + E₂ = 2A·cos(kx)·cos(ωt)")
    print("✓ ¡LA ONDA RESULTANTE NO VIAJA! Solo oscila en su lugar")
    print("✓ Los NODOS (puntos morados) NUNCA se mueven")
    print("✓ Los ANTINODOS (puntos naranja) oscilan con máxima amplitud\n")
    
    fig, ax = plt.subplots(figsize=(14, 8))
    fig.canvas.manager.set_window_title('VENTANA 3 - Onda Estacionaria (NO VIAJA)')
    
    x = np.linspace(0, 2, 1000)
    kx = config.k * x
    
    # Envolvente superior e inferior (fijas en el espacio)
    envolvente_sup = 2 * config.A * np.abs(np.cos(kx))
    envolvente_inf = -2 * config.A * np.abs(np.cos(kx))
    
    # Onda en tiempo real
    onda_resultante, = ax.plot(x, np.zeros_like(x), 'g-', linewidth=2.5)
    
    # Dibujar envolventes
    ax.plot(x, envolvente_sup, 'b--', linewidth=1.5, alpha=0.5, label='Envolvente superior (fija)')
    ax.plot(x, envolvente_inf, 'b--', linewidth=1.5, alpha=0.5, label='Envolvente inferior (fija)')
    ax.fill_between(x, envolvente_inf, envolvente_sup, alpha=0.1, color='green')
    
    # ==========================================
    # MARCAR NODOS Y ANTINODOS
    # ==========================================
    nodos = [0.25, 0.75, 1.25, 1.75]
    for nodo in nodos:
        ax.axvline(x=nodo, color='purple', linestyle=':', alpha=0.8, linewidth=2)
        ax.text(nodo, -1.8, '● NODO', color='purple', fontsize=11, ha='center', 
                fontweight='bold', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    antinodos = [0.0, 0.5, 1.0, 1.5, 2.0]
    for antinodo in antinodos:
        if antinodo > 0 and antinodo < 2:
            ax.axvline(x=antinodo, color='orange', linestyle='--', alpha=0.6, linewidth=1.5)
            ax.text(antinodo, 1.8, '◆ ANTINODO', color='orange', fontsize=11, ha='center', 
                    fontweight='bold', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    ax.set_xlim(0, 2)
    ax.set_ylim(-2.2, 2.2)
    ax.set_xlabel('Posición X (m)', fontsize=12)
    ax.set_ylabel('Amplitud (u.a.)', fontsize=12)
    ax.set_title('VENTANA 3: ONDA ESTACIONARIA - ¡NO VIAJA, SOLO OSCILA!\n'
                'E_R(x,t) = E₁ + E₂ = 2A·cos(kx)·cos(ωt)', 
                 fontsize=12, fontweight='bold', color='green')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', fontsize=10)
    ax.axhline(y=0, color='k', linestyle='-', alpha=0.2)
    
    # ==========================================
    # LEYENDA MOVIDA MÁS ABAJO
    # ==========================================
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    
    legend_elements = [
        Line2D([0], [0], color='green', linewidth=2.5, label='🌊 Onda Estacionaria'),
        Line2D([0], [0], color='blue', linestyle='--', linewidth=1.5, label='📐 Envolventes'),
        Line2D([0], [0], color='purple', linestyle=':', linewidth=2, label='● Nodos'),
        Line2D([0], [0], color='orange', linestyle='--', linewidth=1.5, label='◆ Antinodos'),
        Patch(facecolor='green', alpha=0.1, label='🎯 Oscilación')
    ]
    
    # MOVER LA LEYENDA MÁS ABAJO: cambié el segundo valor de 0.5 a 0.3
    # bbox_to_anchor=(x, y) donde y=0.5 es centro, y=0.3 es más abajo
    legend = ax.legend(handles=legend_elements, loc='center left', 
                       bbox_to_anchor=(1.05, 0.3),  # ← Aquí está el cambio (0.5 → 0.3)
                       fontsize=10, framealpha=0.95, facecolor='white', 
                       edgecolor='black', shadow=True)
    
    # Ajustar espacio
    plt.subplots_adjust(right=0.78)
    
    # Textos informativos
    info_box = ax.text(0.02, 0.92, '', transform=ax.transAxes, 
                        fontsize=10, fontweight='bold',
                        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9))
    
    time_text = ax.text(0.02, 0.85, '', transform=ax.transAxes, 
                        fontsize=10, fontweight='bold',
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    def update(frame):
        t = config.t_array[frame]
        E_estacionaria = 2 * config.A * np.cos(kx) * np.cos(config.omega * t)
        onda_resultante.set_ydata(E_estacionaria)
        
        time_text.set_text(f't = {t:.3f} s | cos(ωt) = {np.cos(config.omega * t):.3f}')
        
        info_box.set_text(f'📍 NODOS: x = 0.25, 0.75, 1.25, 1.75 m\n'
                         f'⭐ ANTINODOS: x = 0.5, 1.0, 1.5 m\n'
                         f'📐 ECUACIÓN: E_R = 2·{config.A}·cos({config.k:.1f}x)·cos({config.omega:.1f}t)')
        
        if np.abs(np.cos(config.omega * t)) > 0.8:
            onda_resultante.set_color('lime')
        elif np.abs(np.cos(config.omega * t)) > 0.4:
            onda_resultante.set_color('green')
        else:
            onda_resultante.set_color('darkgreen')
        
        return onda_resultante, time_text, info_box
    
    ani = FuncAnimation(fig, update, frames=config.frames, 
                       interval=1000/config.fps, blit=True)
    plt.tight_layout()
    plt.show()
    
    # ==========================================
    # RESUMEN FINAL
    # ==========================================
    print("\n" + "="*70)
    print("✅ RESUMEN DE LA DEMOSTRACIÓN")
    print("="*70)
    print("\n📊 VENTANA 1: Onda viajera → DERECHA")
    print("   Ecuación: E₁ = A·cos(kx - ωt)")
    print("   ✓ Se mueve hacia la derecha")
    print("\n📊 VENTANA 2: Onda viajera ← IZQUIERDA")
    print("   Ecuación: E₂ = A·cos(kx + ωt)")
    print("   ✓ Se mueve hacia la izquierda")
    print("\n📊 VENTANA 3: Onda ESTACIONARIA")
    print("   Ecuación: E_R = E₁ + E₂ = 2A·cos(kx)·cos(ωt)")
    print("   ✓ ¡LA ONDA NO VIAJA! Solo oscila en su lugar")
    print("   ✓ NODOS (amplitud cero): x = 0.25, 0.75, 1.25, 1.75 m")
    print("   ✓ ANTINODOS (máx amplitud): x = 0.0, 0.5, 1.0, 1.5, 2.0 m")
    print("\n🎉 DEMOSTRACIÓN EXITOSA DEL PRINCIPIO DE SUPERPOSICIÓN")
    print("   La suma de dos ondas opuestas genera una ONDA ESTACIONARIA")
    print("="*70)

# ==========================================
# VENTANA EXTRA: VISUALIZACIÓN 2D DE NODOS Y ANTINODOS
# ==========================================
def ventana_nodos_antinodos_2d():
    """Visualización 2D de la onda estacionaria"""
    print("\n" + "="*60)
    print("🎨 VISUALIZACIÓN 2D - NODOS Y ANTINODOS")
    print("="*60)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.canvas.manager.set_window_title('2D - Mapa de Nodos y Antinodos')
    
    x = np.linspace(0, 2, 400)
    y = np.linspace(-1, 1, 200)
    X, Y = np.meshgrid(x, y)
    
    # Amplitud máxima
    amplitud = 2 * config.A * np.abs(np.cos(config.k * X))
    
    im = ax.imshow(amplitud, extent=[0, 2, -1, 1], origin='lower', 
                   cmap='hot', aspect='auto', alpha=0.8)
    
    # Nodos
    nodos = [0.25, 0.75, 1.25, 1.75]
    for nodo in nodos:
        ax.axvline(x=nodo, color='blue', linestyle='-', linewidth=2, alpha=0.8)
        ax.text(nodo, 0.8, 'NODO', color='blue', fontsize=11, ha='center', 
                fontweight='bold', bbox=dict(boxstyle='round', facecolor='white'))
    
    # Antinodos
    antinodos = [0.5, 1.0, 1.5]
    for antinodo in antinodos:
        ax.axvline(x=antinodo, color='red', linestyle='--', linewidth=2, alpha=0.8)
        ax.text(antinodo, -0.8, 'ANTINODO', color='red', fontsize=11, ha='center',
                fontweight='bold', bbox=dict(boxstyle='round', facecolor='white'))
    
    ax.set_title('MAPA DE AMPLITUD MÁXIMA - ONDA ESTACIONARIA\n'
                'Líneas AZULES = NODOS | Líneas ROJAS = ANTINODOS', 
                 fontsize=12, fontweight='bold')
    ax.set_xlabel('Posición X (m)', fontsize=11)
    ax.set_ylabel('Amplitud (u.a.)', fontsize=11)
    ax.set_xlim(0, 2)
    ax.set_ylim(-1, 1)
    ax.grid(True, alpha=0.2)
    
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label('Amplitud máxima (u.a.)', fontsize=10)
    
    plt.tight_layout()
    plt.show()

# ==========================================
# MENÚ PRINCIPAL
# ==========================================
def main():
    print("\n" + "="*70)
    print("🎓 PRINCIPIO DE SUPERPOSICIÓN - ONDAS ESTACIONARIAS")
    print("="*70)
    print("\n📚 EXPERIMENTO DIDÁCTICO:")
    print("   → Primero verás la onda viajando a la DERECHA")
    print("   → Luego la onda viajando a la IZQUIERDA")
    print("   → Finalmente la SUPERPOSICIÓN (onda estacionaria)")
    print("\n🎯 OBJETIVO: Demostrar que E₁ + E₂ genera una onda que NO VIAJA")
    
    while True:
        print("\n" + "-"*50)
        print("📂 SELECCIONE UNA OPCIÓN:")
        print("   1. Secuencia completa (DERECHA → IZQUIERDA → ESTACIONARIA)")
        print("   2. Solo onda DERECHA")
        print("   3. Solo onda IZQUIERDA")
        print("   4. Solo onda ESTACIONARIA")
        print("   5. Visualización 2D (Nodos y Antinodos)")
        print("   0. Salir")
        
        opcion = input("\n👉 Opción (0-5): ").strip()
        
        if opcion == '0':
            print("\n👋 ¡Demostración completada!")
            break
        elif opcion == '1':
            ventana_onda_derecha()
            ventana_onda_izquierda()
            ventana_onda_estacionaria()
            print("\n✅ ¡Secuencia completada! La onda resultante NO VIAJA")
        elif opcion == '2':
            ventana_onda_derecha()
        elif opcion == '3':
            ventana_onda_izquierda()
        elif opcion == '4':
            ventana_onda_estacionaria()
        elif opcion == '5':
            ventana_nodos_antinodos_2d()
        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    main()