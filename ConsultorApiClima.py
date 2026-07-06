# Pedir al usuario el ingreso de una ciudad y devolver el clima actual de esa ciudad
import time
from datetime import datetime
import requests

def BUSCAR_CIUDAD(name):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": name}
    response = requests.get(url, params=params)
    r = response.json()
    return r

def DEVOLVER_CLIMA(dicc_ciudad):
    url = "https://api.open-meteo.com/v1/forecast"
    temp_variables = {"apparent_temperature_max", "apparent_temperature_min"}
    params = {"latitude": dicc_ciudad["latitude"], "longitude": dicc_ciudad["longitude"],"daily": ",".join(temp_variables)}
    response = requests.get(url, params=params)
    r = response.json()
    return r

def CLIMA_ACTUAL(clima):
    dia_actual = datetime.today().strftime("%Y-%m-%d")
    indice_hoy = clima["daily"]["time"].index(dia_actual)
    temp_max_hoy = clima["daily"]['apparent_temperature_max'][indice_hoy]
    temp_min_hoy = clima["daily"]['apparent_temperature_min'][indice_hoy]
    return temp_max_hoy,temp_min_hoy, dia_actual

def NOMBRE_CIUDAD(oracion):
    valor = False
    while not valor:
        name_ciudad = input(f"{oracion} (Ingrese 'cancelar' para salir): ")
        if name_ciudad.replace(" ", "").isalpha():
            valor = True
        else:
            print("Ingrese un valor válido")
    return name_ciudad

def OPCION_CIUDADES(opciones):
    i = 1
    valor = False
    print("Seleccione una opción:")
    for opcion in opciones:
        print(f"{i}. {opcion["name"]}, {opcion["country"]}")
        i += 1
    while not valor:
        try:
            num_usuario = int(input("Ingrese el número correspondiente (Ingrese 0 para volver cancelar): "))
            if num_usuario > i or num_usuario < 0:
                print("Ingrese un número dentro del rango.")
            else:
                valor = True
        except ValueError:
            print("Ingrese un valor válido.")
    return num_usuario

def CANCELAR_BUSQUEDA():
    print("saliendo...")
    time.sleep(1)
    print("Programa cerrado.")

name_ciudad = NOMBRE_CIUDAD("Ingrese una ciudad")
json_ubi = BUSCAR_CIUDAD(name_ciudad)
encontrado = False

while not encontrado:
    if name_ciudad.lower() == "cancelar":
        encontrado = True
        CANCELAR_BUSQUEDA()
    elif "results" in json_ubi:
        encontrado = True
        if len(json_ubi["results"]) > 1:
            num_usuario = OPCION_CIUDADES(json_ubi["results"])
            if num_usuario == 0:
                CANCELAR_BUSQUEDA()
            else:
                clima = DEVOLVER_CLIMA(json_ubi["results"][num_usuario - 1])
                clima_max_hoy, clima_min_hoy, dia_actual = CLIMA_ACTUAL(clima)
                fecha = datetime.strptime(dia_actual, "%Y-%m-%d")
                print(f"En {json_ubi["results"][num_usuario - 1]["name"]} el día {fecha.strftime("%d/%m/%Y")} se estima una temperatura máxima de {round(clima_max_hoy,0)} y una mínima de {round(clima_min_hoy,0)}")
        elif len(json_ubi["results"]) == 1:
            clima = DEVOLVER_CLIMA(json_ubi["results"][0])
            clima_max_hoy, clima_min_hoy, dia_actual = CLIMA_ACTUAL(clima)
            fecha = datetime.strptime(dia_actual, "%Y-%m-%d")
            print(f"En {json_ubi["results"][0]["name"]} el día {fecha.strftime("%d/%m/%Y")} se estima una temperatura máxima de {round(clima_max_hoy,0)} y una mínima de {round(clima_min_hoy,0)}")
    else:
        print("No se encuentra la ciudad que busca. Verifique el nombre.")
        name_ciudad = NOMBRE_CIUDAD("Vuelva a insertar un nombre")
        json_ubi = BUSCAR_CIUDAD(name_ciudad)