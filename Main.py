import sys
from pathlib import Path

ROOT_DIR = Path(r"c:\Users\Vero\Desktop\Proyecto Final")
MODULOS_DIR = ROOT_DIR / "Modulos"
sys.path.insert(0, str(MODULOS_DIR))

import Modulos.DetectorBordes
from Modulos.GuardadoImagenes import abrir_carpeta_procesadas, guardar_imagen_procesada
from Modulos.ImagenTomografica import realce_tomografico
from Modulos.ReductorRudio import reducir_ruido
from Modulos.Segmentador import segmentar_otsu, segmentar_kmeans
from Modulos.Visualizador import cargar_imagen, mostrar_imagen

DATA_DIR = ROOT_DIR / "Imagenes tumores"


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


def mostrar_menu_tecnicas(tecnicas_aplicadas=None):
    # Lista simple de técnicas y sus funciones asociadas
    tecnicas = [
        ("Detectar bordes con Canny", Modulos.DetectorBordes.detectar_bordes, "Detecta los bordes más marcados en la imagen usando Canny.", "Canny"),
        ("Detectar bordes con overlay", Modulos.DetectorBordes.detectar_bordes_con_overlay, "Dibuja los bordes detectados sobre la imagen original.", "Overlay"),
        ("Realce tomográfico", Modulos.ImagenTomografica.realce_tomografico, "Mejora el contraste de la imagen para ver mejor la estructura.", "Realce tomográfico"),
        ("Reducción de ruido", Modulos.ReductorRudio.reducir_ruido, "Suaviza la imagen para quitar ruido sin perder detalles clave.", "Reducción de ruido"),
        ("Segmentación Otsu", Modulos.Segmentador.segmentar_otsu, "Separa las zonas claras y oscuras para resaltar posibles tumores.", "Otsu"),
        ("Segmentación K-means", Modulos.Segmentador.segmentar_kmeans, "Agrupa píxeles similares para segmentar zonas de tejido.", "K-means"),
    ]

    tecnicas_disponibles = tecnicas
    if tecnicas_aplicadas:
        tecnicas_disponibles = [
            tecnica for tecnica in tecnicas if tecnica[3] not in tecnicas_aplicadas
        ]

    if not tecnicas_disponibles:
        print("No quedan técnicas por aplicar a esta imagen.")
        return []

    print("\nTécnicas disponibles:")
    for i, (titulo, _, descripcion, _) in enumerate(tecnicas_disponibles, start=1):
        print(f"  {i}. {titulo}")
        print(f"     {descripcion}")
    return tecnicas_disponibles


def ejecutar_tecnica(seleccion, ruta_base_imagen, ruta_imagen, tecnicas, tecnicas_aplicadas):
    # Ejecuta la técnica elegida de forma directa
    if not 1 <= seleccion <= len(tecnicas):
        print("Selección inválida.")
        return None, None

    tecnica = tecnicas[seleccion - 1]
    funcion = tecnica[1]
    nombre_tecnica = tecnica[3]
    resultado = funcion(str(ruta_imagen))
    imagen_procesada = resultado[1] if len(resultado) > 1 else resultado

    ruta_salida = guardar_imagen_procesada(
        ruta_base_imagen,
        imagen_procesada,
        tecnicas_aplicadas + [nombre_tecnica],
    )
    print(f"Imagen guardada en: {ruta_salida}")
    return ruta_salida, nombre_tecnica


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

        ruta_actual = ruta_imagen
        ruta_base_imagen = ruta_imagen
        tecnicas_aplicadas = []

        while True:
            tecnicas = mostrar_menu_tecnicas(tecnicas_aplicadas)
            if not tecnicas:
                accion = solicitar_indice(
                    2,
                    "\nOpciones:\n  1. Elegir otra imagen\n  2. Salir\nElige una opción: "
                )
                if accion == 1:
                    break
                print("Saliendo...")
                abrir_carpeta_procesadas()
                return

            indice_tecnica = solicitar_indice(len(tecnicas), "Ingresa el número de la técnica: ")
            ruta_salida, nombre_tecnica = ejecutar_tecnica(
                indice_tecnica,
                ruta_base_imagen,
                ruta_actual,
                tecnicas,
                tecnicas_aplicadas,
            )
            if ruta_salida is None:
                continue

            tecnicas_aplicadas.append(nombre_tecnica)
            ruta_actual = ruta_salida
            print("\nProcesamiento terminado.")

            accion = solicitar_indice(
                3,
                "\nOpciones:\n  1. Usar otra técnica en la misma imagen\n  2. Elegir otra imagen\n  3. Salir\nElige una opción: "
            )

            if accion == 1:
                if tecnicas_aplicadas:
                    origen = solicitar_indice(
                        2,
                        "\nOpciones:\n  1. Usar otra técnica sobre la imagen original\n  2. Usar otra técnica sobre la imagen procesada actual\nElige una opción: "
                    )
                    if origen == 1:
                        ruta_actual = ruta_imagen
                        ruta_base_imagen = ruta_imagen
                        tecnicas_aplicadas = []
                continue
            if accion == 2:
                break
            print("Saliendo...")
            abrir_carpeta_procesadas()
            return


if __name__ == "__main__":
    main()
