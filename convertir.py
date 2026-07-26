from pathlib import Path
import json
import argparse
from datetime import datetime
import time

from markitdown import MarkItDown

def cargar_configuracion():

    ruta = Path("config.json")

    with ruta.open(
        "r",
        encoding="utf-8"
    ) as archivo:

        configuracion = json.load(archivo)

    return configuracion
def obtener_argumentos(config):

    parser=argparse.ArgumentParser(
        description ='Convierte documentos compatibles a Markdown utilizando MarkitDown'
    )
    parser.add_argument(
        '--categoria',
        choices = config['categorias'],
        help ='Procesa unicamente la categoria indicada'
    )
    parser.add_argument(
        '--forzar',
        action ='store_true',
        help ='Reconstruye los Markdown aunque ya existan'
    )
    return parser.parse_args()

def recorrer_categoria(config, categoria):

    carpeta = Path(config["entrada"]) / categoria

    if not carpeta.exists():
        raise FileNotFoundError(
        f"La carpeta '{carpeta}' no existe."
    )

    archivos=[]

    for archivo in carpeta.rglob("*"):

        if archivo.is_file():

            if archivo.suffix.lower() in config["extensiones"]:
                archivos.append(archivo)
    return archivos

def construir_ruta_salida(archivo, config):

    entrada = Path(config['entrada'])
    salida = Path(config['salida']) 

    ruta_relativa = archivo.relative_to(entrada)

    archivo_salida = salida/ruta_relativa
    archivo_salida = archivo_salida.with_suffix('.md')

    return archivo_salida

def convertir_archivo(archivo, destino):

    destino.parent.mkdir(
    parents=True,
    exist_ok=True
)
    md = MarkItDown()

    resultado = md.convert(archivo)

    destino.write_text(
    resultado.markdown,
    encoding="utf-8"
)
    return destino

def necesita_conversion(archivo, destino, forzar):
    if forzar:
        return True 
    
    if not destino.exists():

        return True

    if archivo.stat().st_mtime > destino.stat().st_mtime:
        return True

    return False

def escribir_log(mensaje):

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open("conversion.log", "a", encoding="utf-8") as archivo_log:
        archivo_log.write(
            f"[{fecha}] {mensaje}\n"
        )

def main():

    inicio = time.time()

    config = cargar_configuracion()
    argumentos = obtener_argumentos(config)

    forzar = argumentos.forzar or config["forzar"]

    analizados = 0
    convertidos = 0
    omitidos = 0
    errores = 0

    categorias = (
        [argumentos.categoria] 
    if argumentos.categoria 
    else config["categorias"]
    )

    for categoria in categorias:

        archivos = recorrer_categoria(config, categoria)
        print(f"\nCategoría: {categoria}") 

        if not archivos:
            print("Sin archivos compatibles")
            continue

        for archivo in archivos:

            analizados += 1

            destino = construir_ruta_salida(archivo, config)

            if necesita_conversion(archivo, destino, forzar):
                try:
                    convertido = convertir_archivo(
                        archivo,
                        destino
                     )

                    mensaje = (
                        f"OK | {categoria} | "
                        f"{archivo} -> {convertido}"
                    )

                    print(f"Convertido: {convertido}")
                    escribir_log(mensaje)
                    convertidos += 1

                except Exception as error:
                    print(f"Error en: {archivo} : {error}")
                    escribir_log(f"ERROR - {archivo}: {error}")
                    errores +=1
            else:
                mensaje = (
                    f"OMITIDO | {categoria} | "
                    f"{archivo} -> {destino}"
                )

                escribir_log(mensaje)
                omitidos +=1


    fin = time.time()
    duracion = fin - inicio

    print("\n==============================")
    print("Resumen de ejecución")
    print("==============================")
    print(f"Archivos analizados: {analizados}")
    print(f"Convertidos: {convertidos}")
    print(f"Omitidos: {omitidos}")
    print(f"Errores: {errores}")
    print(f"Tiempo total de ejecucion: {duracion:.2f} segundos")

    escribir_log("===== RESUMEN DE EJECUCIÓN =====")
    escribir_log(f"Archivos analizados: {analizados}")
    escribir_log(f"Convertidos: {convertidos}")
    escribir_log(f"Omitidos: {omitidos}")
    escribir_log(f"Errores: {errores}")
    escribir_log(f"Tiempo total de ejecucion: {duracion:.2f} segundos")
    escribir_log("==============================")

if __name__ == '__main__':
    main()
