import cv2
import numpy as np
from Visualizador import cargar_imagen, mostrar_resultados

# Realce tomográfico usando CLAHE

def realce_tomografico(ruta_imagen, mostrar=True):
    imagen_pil = cargar_imagen(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    realce = clahe.apply(gris)
    realce_rgb = cv2.cvtColor(realce, cv2.COLOR_GRAY2RGB)

    if mostrar:
        mostrar_resultados([imagen_pil, realce_rgb], ["Original", "Realce tomográfico"])

    return imagen_pil, realce_rgb
