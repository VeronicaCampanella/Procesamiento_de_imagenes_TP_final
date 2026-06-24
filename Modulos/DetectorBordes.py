import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# Detección de bordes con Canny y con overlay de contornos.
# Canny muestra solo el mapa de bordes.
# Overlay dibuja esos bordes encima de la imagen original.


def detectar_bordes(ruta_imagen, mostrar=True, threshold1=100, threshold2=200):
    # Carga y convierte la imagen
    imagen_pil = Image.open(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)

    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    suave = cv2.GaussianBlur(gris, (5, 5), 1.5)
    bordes = cv2.Canny(suave, threshold1, threshold2)

    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

    if mostrar:
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        axes[0].imshow(rgb)
        axes[0].set_title("Original")
        axes[0].axis("off")

        axes[1].imshow(gris, cmap="gray")
        axes[1].set_title("Gris")
        axes[1].axis("off")

        axes[2].imshow(bordes, cmap="gray")
        axes[2].set_title("Bordes")
        axes[2].axis("off")

        plt.tight_layout()
        plt.show()

    return rgb, bordes


def detectar_bordes_con_overlay(ruta_imagen, mostrar=True, color_borde=(0, 255, 0), grosor=2):
    # Carga y dibuja contornos sobre la imagen
    imagen_pil = Image.open(ruta_imagen)
    imagen = cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)

    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    suave = cv2.GaussianBlur(gris, (5, 5), 1.5)
    bordes = cv2.Canny(suave, 100, 200)

    contornos, _ = cv2.findContours(bordes, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    imagen_overlay = imagen.copy()
    cv2.drawContours(imagen_overlay, contornos, -1, color_borde, grosor)

    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
    overlay_rgb = cv2.cvtColor(imagen_overlay, cv2.COLOR_BGR2RGB)

    if mostrar:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        axes[0].imshow(rgb)
        axes[0].set_title("Original")
        axes[0].axis("off")

        axes[1].imshow(overlay_rgb)
        axes[1].set_title("Overlay")
        axes[1].axis("off")

        plt.tight_layout()
        plt.show()

    return rgb, overlay_rgb
