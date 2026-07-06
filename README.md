# 🌦️ Consultor del clima

Aplicación de consola desarrollada en Python que permite consultar la temperatura máxima y mínima estimada para el día actual de cualquier ciudad utilizando la API de Open-Meteo.

## Características

- 🔎 Búsqueda de ciudades por nombre.
- 🌍 Manejo de múltiples coincidencias (por ejemplo, ciudades con el mismo nombre).
- 📍 Selección interactiva de la ciudad deseada.
- 🌡️ Consulta de temperatura máxima y mínima aparente para el día actual.
- ✅ Validación de entradas del usuario.
- ❌ Opción para cancelar la búsqueda en cualquier momento.

## Tecnologías utilizadas

- Python 3
- Requests
- Open-Meteo Geocoding API
- Open-Meteo Weather API

## Instalación

1. Clonar el repositorio.

```bash
git clone https://github.com/tuusuario/nombre-del-repo.git
```

2. Instalar las dependencias.

```bash
pip install requests
```

3. Ejecutar el programa.

```bash
python main.py
```

## Ejemplo de uso

```text
Ingrese una ciudad: Córdoba

Seleccione una opción:
1. Córdoba, Argentina
2. Córdoba, España

Ingrese el número correspondiente: 1

En Córdoba el día 16/04/2026 se estima una temperatura máxima de 22°C y una mínima de 11°C.
```

## Lo que aprendí

Durante este proyecto practiqué:

- Consumo de APIs REST.
- Envío de parámetros mediante solicitudes HTTP.
- Procesamiento de respuestas JSON.
- Modularización mediante funciones.
- Validación de entradas del usuario.
- Manejo de fechas con `datetime`.
