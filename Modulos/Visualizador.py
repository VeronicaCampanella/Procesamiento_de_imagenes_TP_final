import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# Carga y muestra imagenes simples

def cargar_imagen(ruta_imagen):
    return Image.open(ruta_imagen).convert("RGB")


def mostrar_imagen(imagen, titulo="Imagen"):
    if isinstance(imagen, Image.Image):
        imagen = np.array(imagen)

    plt.figure(figsize=(6, 6))
    cmap = "gray" if imagen.ndim == 2 else None
    plt.imshow(imagen, cmap=cmap)
    plt.title(titulo)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def mostrar_resultados(imagenes, titulos, filas=1):
    columnas = len(imagenes)
    fig, axes = plt.subplots(filas, columnas, figsize=(5 * columnas, 4 * filas))

    if isinstance(axes, plt.Axes):
        axes = [axes]
    else:
        axes = axes.flatten()

    for ax, imagen, titulo in zip(axes, imagenes, titulos):
        if isinstance(imagen, Image.Image):
            imagen = np.array(imagen)

        cmap = "gray" if imagen.ndim == 2 else None
        ax.imshow(imagen, cmap=cmap)
        ax.set_title(titulo)
        ax.axis("off")

    plt.tight_layout()
    plt.show()
