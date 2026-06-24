import cv2
import numpy as np
from Visualizador import cargar_imagen, mostrar_resultados

# Otsu usa un umbral automático para separar claro / oscuro.
# K-means agrupa píxeles similares en k colores.

def segmentar_otsu(ruta_imagen, mostrar=True):
    imagen_pil = cargar_imagen(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # Otsu busca el mejor umbral para dividir la imagen en dos partes
    blur = cv2.GaussianBlur(gris, (5, 5), 0)
    _, otsu = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    region = cv2.bitwise_and(imagen, imagen, mask=otsu)
    region_rgb = cv2.cvtColor(region, cv2.COLOR_BGR2RGB)

    if mostrar:
        mostrar_resultados([imagen_pil, otsu, region_rgb], ["Original", "Otsu", "Región"])

    return imagen_pil, region_rgb


def segmentar_kmeans(ruta_imagen, k=3, mostrar=True):
    imagen_pil = cargar_imagen(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)
    datos = imagen.reshape((-1, 3)).astype(np.float32)

    # K-means agrupa pixeles por color en k grupos
    criterio = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, labels, centros = cv2.kmeans(datos, k, None, criterio, 10, cv2.KMEANS_RANDOM_CENTERS)
    centros = np.uint8(centros)
    segmentado = centros[labels.flatten()].reshape(imagen.shape)
    segmentado_rgb = cv2.cvtColor(segmentado, cv2.COLOR_BGR2RGB)

    if mostrar:
        mostrar_resultados([imagen_pil, segmentado_rgb], ["Original", f"K-means k={k}"])

    return imagen_pil, segmentado_rgb
