# Proyecto Final - Procesamiento de Imágenes (Resonancias Magnéticas)

Descripción
- Aplicación interactiva en consola que carga imágenes desde la carpeta `Imagenes tumores` y aplica técnicas de procesamiento de imagen (bordes, realce, reducción de ruido, segmentación).

Archivos principales
- `Main.py`: Interfaz en consola para seleccionar imagen y técnica.
- `requirements.txt`: Dependencias del proyecto.
- `Modulos/`: Contiene las funciones de procesamiento y visualización.

Requisitos
- Python 3.8+
- Instalar dependencias:

```bash
pip install -r requirements.txt
```

Uso
1. Ejecuta:

```bash
python Main.py
```

2. Sigue las indicaciones en consola para:
- Seleccionar una imagen de `Imagenes tumores`.
- Elegir una técnica a aplicar (Canny, overlay, realce, reducción de ruido, Otsu, K-means).
- Después de aplicar una técnica podrás: cargar otra imagen, aplicar otra técnica sobre la misma imagen, o salir.

Notas
- Las imágenes se muestran con ventanas de Matplotlib; cierra la ventana para continuar.
- Si recibes un error `ModuleNotFoundError: No module named 'cv2'`, asegúrate de haber instalado las dependencias con `pip install -r requirements.txt`.

Sugerencias
- Añade tus propias imágenes dentro de `Imagenes tumores` respetando subcarpetas si lo deseas.
- Si quieres exportar resultados en disco, puedo añadir una opción para guardar las imágenes procesadas.

Contacto
- Si quieres que pruebe el flujo en tu entorno, dime y lo ejecuto aquí.
