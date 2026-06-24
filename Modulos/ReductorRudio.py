import cv2
import numpy as np
from Visualizador import cargar_imagen, mostrar_resultados

# Suaviza la imagen para quitar ruido

def reducir_ruido(ruta_imagen, mostrar=True):
    imagen_pil = cargar_imagen(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)

    suave = cv2.bilateralFilter(imagen, d=9, sigmaColor=75, sigmaSpace=75)
    suave_rgb = cv2.cvtColor(suave, cv2.COLOR_BGR2RGB)

    if mostrar:
        mostrar_resultados([imagen_pil, suave_rgb], ["Original", "Ruido reducido"])

    return imagen_pil, suave_rgb
