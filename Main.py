import sys
from pathlib import Path

ROOT_DIR = Path(r"c:\Users\Vero\Desktop\Proyecto Final")
MODULOS_DIR = ROOT_DIR / "Modulos"
sys.path.insert(0, str(MODULOS_DIR))

import Modulos.DetectorBordes
from Modulos.ImagenTomografica import realce_tomografico
from Modulos.ReductorRudio import reducir_ruido
from Modulos.Segmentador import segmentar_otsu, segmentar_kmeans
from Modulos.Visualizador import cargar_imagen, mostrar_imagen

DATA_DIR = Path(r"c:\Users\Vero\Desktop\Proyecto Final\Imagenes tumores")


def buscar_imagenes(directorio):
    # Busca todos los archivos en la carpeta y devuelve rutas ordenadas
    if not directorio.exists():
        return []
    return sorted(
        ruta.relative_to(ROOT_DIR)
        for ruta in directorio.rglob("*")
        if ruta.is_file()
    )


def solicitar_indice(maximo, mensaje):
    # Pide un número válido hasta que el usuario lo ingrese correctamente
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit():
            valor = int(texto)
            if 1 <= valor <= maximo:
                return valor
        print("Entrada inválida. Prueba con un número válido.")


def mostrar_menu_tecnicas():
    # Lista simple de técnicas y sus funciones asociadas
    tecnicas = [
        ("Detectar bordes con Canny", Modulos.DetectorBordes.detectar_bordes,
         "Detecta los bordes más marcados en la imagen usando Canny."),
        ("Detectar bordes con overlay", Modulos.DetectorBordes.detectar_bordes_con_overlay,
         "Dibuja los bordes detectados sobre la imagen original."),
        ("Realce tomográfico", Modulos.ImagenTomografica.realce_tomografico,
         "Mejora el contraste de la imagen para ver mejor la estructura."),
        ("Reducción de ruido", Modulos.ReductorRudio.reducir_ruido,
         "Suaviza la imagen para quitar ruido sin perder detalles clave."),
        ("Segmentación Otsu", Modulos.Segmentador.segmentar_otsu,
         "Separa las zonas claras y oscuras para resaltar posibles tumores."),
        ("Segmentación K-means", Modulos.Segmentador.segmentar_kmeans,
         "Agrupa píxeles similares para segmentar zonas de tejido."),
    ]

    print("\nTécnicas disponibles:")
    for i, (titulo, _, descripcion) in enumerate(tecnicas, start=1):
        print(f"  {i}. {titulo}")
        print(f"     {descripcion}")
    return tecnicas


def ejecutar_tecnica(seleccion, ruta_imagen, tecnicas):
    # Ejecuta la técnica elegida de forma directa
    if 1 <= seleccion <= len(tecnicas):
        funcion = tecnicas[seleccion - 1][1]
        funcion(str(ruta_imagen))
    else:
        print("Selección inválida.")


def main():
    imagenes = buscar_imagenes(DATA_DIR)
    if not imagenes:
        print("No se encontraron imágenes en la carpeta.")
        return

    while True:
        # Mostrar imágenes disponibles
        print("Selecciona una imagen:")
        for i, ruta in enumerate(imagenes, start=1):
            print(f"  {i}. {ruta}")

        indice_imagen = solicitar_indice(len(imagenes), "Ingresa el número de la imagen: ")
        ruta_imagen = ROOT_DIR / imagenes[indice_imagen - 1]

        print(f"\nImagen elegida: {ruta_imagen}")
        imagen_original = cargar_imagen(ruta_imagen)
        mostrar_imagen(imagen_original, "Imagen original")

        while True:
            tecnicas = mostrar_menu_tecnicas()
            indice_tecnica = solicitar_indice(len(tecnicas), "Ingresa el número de la técnica: ")
            ejecutar_tecnica(indice_tecnica, ruta_imagen, tecnicas)
            print("\nProcesamiento terminado.")

            accion = solicitar_indice(
                3,
                "\nOpciones:\n  1. Usar otra técnica en la misma imagen\n  2. Elegir otra imagen\n  3. Salir\nElige una opción: "
            )

            if accion == 1:
                continue
            if accion == 2:
                break
            if accion == 3:
                print("Saliendo...")
                return


if __name__ == "__main__":
    main()
