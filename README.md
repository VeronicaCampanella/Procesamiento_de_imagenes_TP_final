# Proyecto Final - Técnicas del Procesamiento de Imágenes

## Descripción
Este proyecto fue desarrollado como trabajo final para la materia "Técnicas del Procesamiento de Imágenes", correspondiente a la Tecnicatura de Ciencia de Datos e Inteligencia Artificial del IFTS 18 (Instituto de Formación Técnica Superior).  

Fue realizado por los alumnos Gonzalo Juárez, Florencia Martínez y Verónica Belen Campanella.  

La propuesta del proyecto consistió en crear una aplicación interactiva que permita aplicar técnicas de procesamiento de imágenes a resonancias magnéticas cerebrales, tanto con tumores como sin ellos. El objetivo principal es facilitar la visualización y el análisis preliminar de estas imágenes, con el fin de apoyar la identificación de estructuras relevantes y contribuir a la detección de posibles anomalías que puedan ser de utilidad en contextos médicos y diagnósticos.

## Objetivo del proyecto
El proyecto está pensado como una herramienta educativa y de apoyo visual para explorar cómo distintas técnicas de procesamiento pueden mejorar la interpretación de imágenes médicas. En particular, busca mostrar cómo se pueden resaltar características importantes en imágenes de resonancia magnética para favorecer la identificación de posibles tumores y la comprensión de su distribución en el cerebro.

## Técnicas implementadas
La aplicación permite aplicar varias técnicas de procesamiento sobre imágenes seleccionadas:

- Detectar bordes con Canny: identifica los bordes más marcados de la imagen.
- Detectar bordes con overlay: superpone los bordes detectados sobre la imagen original.
- Realce tomográfico: mejora el contraste para resaltar detalles estructurales.
- Reducción de ruido: suaviza la imagen para disminuir artefactos y mejorar la visualización.
- Segmentación por Otsu: separa regiones claras y oscuras mediante un umbral automático.
- Segmentación por K-means: agrupa píxeles similares para resaltar regiones con características comparables.

Además, el programa permite aplicar varias técnicas de forma secuencial sobre una misma imagen, guardar los resultados en una carpeta de salida y abrir dicha carpeta al finalizar.

## Estructura del proyecto
- `Main.py`: interfaz principal en consola para seleccionar imágenes y técnicas.
- `Modulos/`: contiene los módulos para procesamiento, visualización y guardado de resultados.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.
- `Imagenes tumores/`: carpeta con las imágenes de entrada.
- `Imagenes Procesadas/`: carpeta donde se guardan las imágenes resultantes.

## Requisitos
- Python 3.8+
- Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Uso
1. Ejecuta:

```bash
python Main.py
```

2. Sigue las indicaciones en consola para:
- Seleccionar una imagen de `Imagenes tumores`.
- Elegir una técnica a aplicar.
- Aplicar varias técnicas sobre la misma imagen si lo deseas.
- Seleccionar una imagen diferente.
- Salir y abrir la carpeta con las imágenes procesadas.


