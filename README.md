# Markitdown Converter

Herramienta desarrollada en Python para automatizar la transformación de documentos extensos en diferentes formatos a archivos Markdown estructurados, facilitando su lectura, procesamiento y utilización en flujos de trabajo basados en inteligencia artificial.

## Descripción

Actualmente, gran parte de la información disponible se encuentra almacenada en documentos no estructurados o con estructuras complejas, lo que dificulta su análisis eficiente por sistemas automatizados.

Este proyecto surge como una solución para transformar documentos en diferentes formatos y con distintos tipos de recursos embebidos en archivos Markdown, un formato liviano y estructurado que facilita el procesamiento automático y la interpretación por modelos de lenguaje.

La herramienta permite convertir, organizar y gestionar grandes volúmenes de información documental, manteniendo la estructura original de almacenamiento, evitando conversiones innecesarias y registrando cada ejecución para garantizar trazabilidad del proceso.

## Objetivo

El objetivo principal es facilitar la preparación de documentos para procesos de análisis asistidos por inteligencia artificial, optimizando el acceso a la información y reduciendo el tiempo necesario para realizar búsquedas, revisiones o extracción y organización de conocimiento.

## Aplicaciones

Esta herramienta puede utilizarse para:

- Preparación de documentos para análisis mediante inteligencia artificial.
- Screening y revisión rápida de grandes volúmenes de información.
- Extracción de información específica dentro de colecciones documentales.
- Organización y estructuración de bases de conocimiento.
- Preparación de documentos para sistemas de búsqueda inteligente y asistentes basados en IA.

## Características principales

- Conversión automática de documentos compatibles a Markdown.
- Soporte para múltiples extensiones de entrada.
- Conservación de la estructura original de carpetas.
- Procesamiento organizado por categorías.
- Filtro de formatos permitidos mediante configuración externa.
- Detección de archivos nuevos o modificados.
- Procesamiento incremental para evitar conversiones redundantes.
- Modo forzado para reconstruir conversiones existentes.
- Registro histórico mediante archivos de log.
- Resumen final de ejecución con métricas del proceso.

## Estructura del proyecto

```text
Markitdown-Converter/
│
├── convertir.py
├── config.json
├── requirements.txt
├── README.md
├── .gitignore
│
├── example_input/
│   └── ejemplo.pdf
│
└── example_output/
    └── ejemplo.md
```

## Requisitos

- Python 3.11 o superior

## Instalación

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual:

```powershell
.venv\Scripts\activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración

La herramienta utiliza un archivo `config.json` para definir los parámetros de ejecución.

Ejemplo:

```json
{
    "entrada": "Entrada",
    "salida": "Salida",
    "categorias": [
        "papers",
        "otros"
    ],
    "extensiones": [
        ".pdf",
        ".docx"
    ],
    "forzar": false
}
```

## Uso

Ejecutar la conversión:

```bash
python convertir.py
```

Procesar únicamente una categoría específica:

```bash
python convertir.py --categoria papers
```

Forzar la conversión de archivos existentes:

```bash
python convertir.py --forzar
```

Ejemplo de ejecución:

```text
Categoría: papers

Convertido: Salida/papers/documento.md

==============================
Resumen de ejecución
==============================
Archivos analizados: 1
Convertidos: 1
Omitidos: 0
Errores: 0
Tiempo total de ejecución: 12.45 segundos
```

## Tecnologías utilizadas

- Python
- MarkItDown
- pathlib
- argparse
- JSON
- Automatización de procesos
- Gestión de archivos

## Próximas mejoras

- Separación del código en módulos independientes.
- Incorporación de una interfaz gráfica.
- Mejoras en métricas de rendimiento.
- Ampliación de formatos soportados.
- Integración con pipelines de análisis documental basados en IA.
- Implementación de pruebas automatizadas.