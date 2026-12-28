



# Tomtom
  
Módulo para enviar registros al Rocketbot Orchestrator y alertas a los correos electrónicos configurados en el proceso.  

*Read this in other languages: [English](Manual_Tomtom_.md), [Português](Manual_Tomtom_.pr.md), [Español](Manual_Tomtom_.es.md)*
  
![banner](imgs/banner-tomtom.png)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Validar Dirección
  
Validar Dirección
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Api Key||ovx7TZ12QkCKXbDX04u|
|Dirección||Agustinas 833 Santiago|
|Tiempo de espera opcional (segundos)|Tiempo máximo de espera de la respuesta de Tomtom, en segundos. Por defecto 60 segundos.|60|
|Asignar resultado a variable||Variable|
