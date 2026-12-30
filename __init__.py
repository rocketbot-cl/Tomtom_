# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"
    
    pip install <package> -t .

"""

import requests
import math

DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta


def to_seconds(value, default):
    import math
    
    if value in (None, ""):
        return default
    
    try:
        value = float(value)
    except (ValueError):
        raise Exception("The timeout must be a number of seconds.")
    
    if not math.isfinite(value) or value <= 0:
        raise Exception("The timeout must be a positive number of seconds.")
    return value


def request(method, url, timeout, **kwargs):
    
    import requests
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to Tomtom within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Tomtom did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with Tomtom: {e}") from e




module = GetParams("module")

if module == "getDir":

    try:

        api_key = GetParams("api_key")
        ciudad_ = GetParams("ciudad_")
        dir_ = GetParams("dir_")
        timeout= (DEFAULT_CONNECT_TIMEOUT, to_seconds(GetParams('timeout'), DEFAULT_READ_TIMEOUT))
        var_ = GetParams("var_")

        # params
        country = "CL"

        if not dir_:
            raise Exception('Debe ingresar una dirección')
        else:

            URL_ = "https://api.tomtom.com/search/2/geocode/" + dir_ + ".json?countrySet=" + country + "&key=" + api_key + ""
            #URL_ = "https://api.tomtom.com/search/2/structuredGeocode.json?countryCode="+ country +"&crossStreet=" + dir_ + "&municipality=" + ciudad_ + "&key=" + api_key + ""

           

            data = request("GET", URL_, timeout=timeout)
            data = data.json()

            print(data)

        SetVar(var_,data)

    except Exception as e:
        PrintException()
        raise(e)
