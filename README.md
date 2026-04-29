# CONECTIPCA ANALIZER

> CONECTIPCA ANALIZER es un progama de analisis Especifico con respecto al trafico de los equipos de red de las empresas

## Libraries
```md

1. Python (3.12.4)
2. Flet (0.23.2)
3. datetime
4. Postgresql 
5. psycopg2 (2.9.9)
6. sys
7. os


```

## Installation
```md

1. Tener pre-instalado un servidor Zabbix con la base de datos Postgresql conocer las credenciales de la base de datos y permitir el acceso remoto.
    (Este Paso es importante ya que en el mismo servidor de la base de datos se creara la base de datos de la Aplicacion)
2. Instalar python 3.12.4 desde la pagina oficial siguiendo el siguiente link: https://www.python.org/ftp/python/3.12.4/python-3.12.4-amd64.exe 
3. en la ruta V_1/Data_Bases editar el archivo: Data_Bases.py Cambiar las Variables USER, PASSWORD, HOST y PORT (Preferiblemente con las credenciales del user postgres)
4. Luego de editar las variables y guardar el archivo, ejecutar el archivo INSTALL.bat, el cual empezara el proceso de instalacion automatico
5. Ejecutar el archivo.exe en la carpeta CONECTIPCA_ANALIZER 

```