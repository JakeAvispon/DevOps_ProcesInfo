import json
import csv
import datetime
import sys
import os

def main():
    # Uso: python procesador.py pokemon.json "Acero" "V1.0-Pokedex"
    if len(sys.argv) < 4:
        print("Uso: python procesador.py <archivo.json> <tipo_a_filtrar> <version>")
        sys.exit(1)

    input_file = sys.argv[1]
    tipo_filtro = sys.argv[2]
    version = sys.argv[3]
    
    output_file = f"reporte_tipo_{tipo_filtro.lower()}.csv"
    log_file = "backup.log"
    datos_filtrados = []

    # a) y b) Lectura y Filtrado por Tipo
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for pkmn in data:
                # Comprobamos si el tipo coincide con Tipo1 o Tipo2
                if pkmn.get('Tipo1') == tipo_filtro or pkmn.get('Tipo2') == tipo_filtro:
                    datos_filtrados.append(pkmn)
    except Exception as e:
        print(f"Error procesando el archivo: {e}")
        sys.exit(1)

    # c) Generar archivo con los resultados obtenidos
    if datos_filtrados:
        try:
            with open(output_file, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=datos_filtrados[0].keys())
                writer.writeheader()
                writer.writerows(datos_filtrados)
        except Exception as e:
            print(f"Error escribiendo el CSV: {e}")
            sys.exit(1)

    # d) Registrar la actividad en el backup.log
    fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mensaje_log = f"[{fecha_hora}] Pokedex: {input_file} | Busqueda: Tipo {tipo_filtro} | Encontrados: {len(datos_filtrados)} | Version: {version}\n"
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(mensaje_log)

    print(f"Reporte de tipo {tipo_filtro} completado.")

if __name__ == '__main__':
    main()