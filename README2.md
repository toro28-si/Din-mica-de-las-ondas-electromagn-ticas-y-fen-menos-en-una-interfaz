# Dinámica de Ondas Electromagnéticas y Fenómenos en una Interfaz

## Descripción General

Este repositorio contiene los códigos desarrollados en Python para apoyar el estudio de la dinámica de ondas electromagnéticas, la formación de ondas estacionarias y el comportamiento de la luz en interfaces dieléctricas mediante los coeficientes de Fresnel.

Los programas fueron desarrollados como parte de la unidad **"Dinámica de las Ondas Electromagnéticas y Fenómenos en una Interfaz"** de la materia de Diseño Experimental.

---

# Requisitos

Instalar las siguientes bibliotecas:

```bash
pip install numpy matplotlib
```

---

# Código 1: Coeficientes de Fresnel

## Objetivo

Modelar numéricamente la reflexión y transmisión de una onda electromagnética al incidir sobre una interfaz entre dos medios con distintos índices de refracción.

## Fundamento Teórico

Se implementan las ecuaciones de Fresnel para calcular:

* Reflectancia perpendicular ((R_s))
* Reflectancia paralela ((R_p))
* Transmitancia perpendicular ((T_s))
* Transmitancia paralela ((T_p))

Además se identifican fenómenos importantes como:

* Ángulo de Brewster
* Ángulo crítico
* Reflexión total interna

## Casos Simulados

### Aire → Vidrio

* (n_1 = 1.0)
* (n_2 = 1.5)

Se observa el ángulo de Brewster y la evolución de los coeficientes de reflexión y transmisión.

### Vidrio → Aire

* (n_1 = 1.5)
* (n_2 = 1.0)

Se observa la aparición de la reflexión total interna para ángulos mayores al ángulo crítico.

## Resultados

El programa genera:

* `fresnel_aire_vidrio.png`
* `fresnel_vidrio_aire.png`

---

# Código 2: Principio de Superposición y Ondas Estacionarias

## Objetivo

Demostrar visualmente cómo la superposición de dos ondas armónicas que viajan en sentidos opuestos produce una onda estacionaria.

## Ecuaciones Utilizadas

Onda viajera hacia la derecha:

[
E_1(x,t)=A\cos(kx-\omega t)
]

Onda viajera hacia la izquierda:

[
E_2(x,t)=A\cos(kx+\omega t)
]

Superposición:

[
E_R(x,t)=E_1+E_2
]

Resultado:

[
E_R(x,t)=2A\cos(kx)\cos(\omega t)
]

## Funcionalidades

El programa incluye:

### Ventana 1

Visualización de una onda viajera propagándose hacia la derecha.

### Ventana 2

Visualización de una onda viajera propagándose hacia la izquierda.

### Ventana 3

Formación de una onda estacionaria mediante superposición.

Se muestran:

* Nodos
* Antinodos
* Envolventes
* Oscilación temporal

### Ventana Extra

Mapa bidimensional de amplitud para visualizar claramente la distribución espacial de nodos y antinodos.

## Conceptos Verificados

* Principio de superposición
* Ondas estacionarias
* Nodos
* Antinodos
* Dependencia espacial y temporal de la amplitud

---

# Código 3: Animaciones de Ondas 1D, 2D y 3D

## Objetivo

Visualizar la propagación de ondas en diferentes dimensiones y verificar experimentalmente la velocidad de fase:

[
v=\frac{\omega}{k}
]

## Simulaciones Incluidas

### Onda Viajera 1D

Representación de una onda armónica propagándose en una dimensión.

Se incluye un punto de fase constante para verificar visualmente la velocidad de propagación.

---

### Onda Viajera 2D

Representación de frentes de onda planos avanzando en la dirección (x).

Se añade una línea de referencia que sigue la trayectoria teórica:

[
x=vt
]

---

### Onda Radial 2D

Simulación de una onda circular expandiéndose desde una fuente puntual.

Se incorpora un frente de fase teórico:

[
r=vt
]

para verificar la velocidad de propagación radial.

---

### Onda Electromagnética 3D

Visualización tridimensional de una onda electromagnética plana.

Se representan simultáneamente:

* Campo eléctrico (E)
* Campo magnético (B)
* Dirección de propagación

Mostrando la perpendicularidad característica de las soluciones de las ecuaciones de Maxwell.

## Conceptos Verificados

* Velocidad de fase
* Frentes de onda
* Propagación unidimensional
* Propagación bidimensional
* Ondas radiales
* Ondas electromagnéticas tridimensionales
* Relación entre los campos eléctrico y magnético

---

# Autor

Rodrigo Alejandro Estrada Espinoza
Fernanda Castillo Flores 
Christian Eduardo Reyes Romo 


Facultad de Ciencias Físico Matemáticas

Universidad Autónoma de Coahuila

---

# Licencia

Este proyecto fue desarrollado con fines académicos y educativos.
