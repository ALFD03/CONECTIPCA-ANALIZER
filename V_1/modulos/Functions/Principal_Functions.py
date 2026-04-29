
#!  ---------- Librerias ----------
#?  ---------- Librerias de Directorios ----------
import sys
import os
#*  Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

#?  ---------- Librerias Principales ----------
import flet as ft
from modulos.objects import Principal_objects
from modulos.objects import Configuration_objects
from modulos.Functions import Configuration_Functions
import datetime as dt
from Data_Bases.Data_Bases import psql
from Data_Bases.Data_Bases import zabbix

#!  ---------- Funciones de pagina principal ----------

#?      ---------- Funcion  de Objetos Device List ----------
def Function_Device_List (e,page:ft.Page):
    with psql.cursor() as cursor:
        cursor.execute('SELECT * FROM devices;')
        devices = cursor.fetchall()
    for device in devices:
        Principal_objects.Device_List.options.append(ft.dropdown.Option(device[0]))
    page.update()

#?      ---------- Funcion  de Objetos Item List ----------
def Function_Item_List(e,page: ft.Page):
    Principal_objects.Item_List.options.clear()
    with psql.cursor() as cursor_1:
        cursor_1.execute('SELECT item_name FROM public.items WHERE device_name = %s;',(Principal_objects.Device_List.value,))
        Device = cursor_1.fetchall()
    for i in Device:
        Principal_objects.Item_List.options.append(ft.dropdown.Option(i[0]))
    Principal_objects.Start_Analizer.disabled = False
    page.update()


#?      ---------- Funcion de Date ----------
def Function_Date(e,page:ft.Page):
    page.add(Principal_objects.Date_Picker)
    page.overlay.append(Principal_objects.Date_Picker)
    Principal_objects.Date_Picker.open = True
    Principal_objects.Date.value = None
    page.update()
    
def Function_Date_Picker(e,page:ft.Page):
    Principal_objects.Date.value = Principal_objects.Date_Picker.value.strftime("%Y-%m-%d")
    Principal_objects.Date_Picker.open = False
    page.update()
    page.overlay.clear()
    
#?      ---------- Funcion de objeto Start Anailizer ----------
def Function_Start_Analizer(e,page: ft.Page):
    #*   Variables Auxiliares
    Date_Interval_Start = []
    Date_Interval_End = []
    Date = 0
    Start_Interval = None
    End_Interval = None
    Item_Type = None
    Intervals = {}
    Weighted_Array = 0
    Aux_Array = []
    Iterator_1 = 0
    Iterator_2 = 0
    Standard_Desviation = 0.0
    Global_Array = []
    Global_Weighted_Array = 0
    Global_Standard_Desviation = 0
    Global_min = " "
    Global_max = " "
    
    
    #*   Condicional de no Null
    if Principal_objects.Device_List.value is None or Principal_objects.Item_List.value is None or Principal_objects.Date.value is None:
        Principal_objects.Result_Label.value = "Alguno de los Campos Obligatorios es Nulo, Rellene los Campos"
        Principal_objects.Start_Analizer.disabled = True
    #*   Ejecucion
    else:
        Principal_objects.Result_Label.value = 'Procesando su respuesta, Espere un momento'
        Principal_objects.Start_Analizer.disabled = True
        page.update()
        #*   Proceso de Creacion de Intervalo
        Date = dt.datetime.strptime(Principal_objects.Date.value, "%Y-%m-%d")
        for i in range(24):
            Start_Interval = Date + dt.timedelta(hours=i)
            End_Interval = Start_Interval + dt.timedelta(minutes=59)
            
            Date_Interval_Start.append(int(Start_Interval.timestamp()))
            Date_Interval_End.append(int(End_Interval.timestamp()))
        
        
        #*   Cursor de Tipo de Item  
        with psql.cursor() as cursor_2:
            cursor_2.execute("SELECT item_type FROM public.items WHERE item_name = %s;",(Principal_objects.Item_List.value,))
            Item_Type = cursor_2.fetchall()
        Item_Type = Item_Type[0]
        Item_Type = str(Item_Type)
        Item_Type = Item_Type[Item_Type.find('(')+1:Item_Type.find(',',Item_Type.find('(')+1)]

        #*   Cursor de Codigo de Item
        with psql.cursor() as cursor_3:
            cursor_3.execute("SELECT item_code FROM public.items WHERE item_name = %s;",(Principal_objects.Item_List.value,))
            Item_Code = cursor_3.fetchone()
        Item_Code = str(Item_Code)
        index_star = Item_Code.find('(') + 1
        index_end = Item_Code.find(",",index_star)
        Item_Code = Item_Code[index_star:index_end]
        #*   Validacion del Tipo de Item
        if Item_Type == 0:  # Tipo Cola
            #*   Bucle para moverse en cada rango de Horas en la Fecha
            for i in range(24):
                Weighted_Array = 0
                Aux_Array = []
                Standard_Desviation = 0.0
                Iterator_1 = 0
                Iterator_2 = 0
                
                try:
                    #*   Cursor de Extraccion de datos
                    with zabbix.cursor() as cursor_4:
                        cursor_4.execute('SELECT value FROM history WHERE itemid = %s AND value <= 1000000000 AND clock >= %s AND clock <= %s;',(Item_Code,Date_Interval_Start[i],Date_Interval_End[i]))
                        Intervals[f'Interval_{i}'] = cursor_4.fetchall()
                    
                    #*   Bucle para Organizado de Datos y Promedio Ponderado
                    for j in Intervals[f'Interval_{i}']:
                        aux = j[0]
                        aux = str(aux)
                        start = aux.find("(") + 1
                        end = aux.find(",", start)
                        val = aux[start:end]
                        if val:
                            if float(val) > 0.0:
                                Iterator_1 += 1
                                Weighted_Array += float(val) / 1e+6
                                Aux_Array.append(float(val) / 1e+6)
                                
                    #*    Respuestas del Sistema
                    minimun = str(round(min(Aux_Array),2)) + " Mbps"    #Minimo Valor Encontrado
                    maximun = str(round(max(Aux_Array),2)) + " Mbps"    #Maximo Valor Encontrado
                    #*   Promedio Ponderado
                    Printabel_Weighted_Average = str(round((Weighted_Array / Iterator_1),2)) + " Mbps"
                    Weighted_Average = round((Weighted_Array / Iterator_1),2)
                        
                    #*   Bucle para Organizar Datos y Promedio de la Desviacion Estandar
                    for j in Intervals[f'Interval_{i}']:
                        aux = j[0]
                        aux = str(aux)
                        start = aux.find("(") + 1
                        end = aux.find(",", start)
                        val = aux[start:end]
                        if val:
                            val = float(val) / 1e+6
                            if val >= Weighted_Average:
                                Iterator_2 += 1
                                Standard_Desviation += val
                    
                    # Respuesta del Promedio de la Desviacion Estandar
                    Printabel_Standard_Desviation = str(round((Standard_Desviation / Iterator_2),2)) + " Mbps"
                        
                    Global_Array.append(Weighted_Average)
                    Global_Weighted_Array += Weighted_Average
                    Global_Standard_Desviation += round((Standard_Desviation / Iterator_2),2)
                
                except:
                    minimun = 0
                    Printabel_Weighted_Average = 0
                    maximun = 0
                    Printabel_Standard_Desviation = 0
                    Global_Array.append(0)
                    Global_Weighted_Array += 0
                    Global_Standard_Desviation += 0
                    
                # Cambio de Datos en Tabla
                Principal_objects.Values_Interval[f'Value_{i+1}hr'].value = f"Resultados:\nValor Minimo: {minimun}\nPromedio Ponderado: {Printabel_Weighted_Average}\nValor Maximo: {maximun}\nDesviacion Estandar: {Printabel_Standard_Desviation}"
                
                
                
        else:   # Tipo Interface
            #*   Bucle para moverse en cada rango de Horas en la Fecha
            for i in range(24):
                Weighted_Array = 0
                Aux_Array = []
                Standard_Desviation = 0.0
                Iterator_1 = 0
                Iterator_2 = 0
                try:
                    #*   Cursor para Extracion de Datos
                    with zabbix.cursor() as cursor_4:
                        cursor_4.execute('SELECT value FROM public.history_uint WHERE itemid = %s AND value <= 1000000000 AND clock >= %s AND clock <= %s;',(Item_Code,Date_Interval_Start[i],Date_Interval_End[i]))
                        Intervals[f'Interval_{i}'] = cursor_4.fetchall()
                        
                    #*   Bucle para Organizado de Datos y Promedio Ponderado
                    for j in Intervals[f'Interval_{i}']:
                        aux = j[0]
                        aux = str(aux)
                        start = aux.find("'") + 1
                        end = aux.find("'", start)
                        val = aux[start:end]
                        if val:
                            if float(val) > 0.0:
                                Iterator_1 += 1
                                Weighted_Array += float(val) / 1e+5
                                Aux_Array.append(float(val) / 1e+5)
                        
                    #*    Respuestas del Sistema      
                    minimun = str(round(min(Aux_Array),2)) + " Mbps"    #Minimo Valor Encontrado
                    maximun = str(round(max(Aux_Array),2)) + " Mbps"    #Maximo Valor Encontrado
                    #*   Promedio Ponderado
                    Printabel_Weighted_Average = str(round((Weighted_Array / Iterator_1),2)) + " Mbps"
                    Weighted_Average = round((Weighted_Array / Iterator_1),2)
                        
                    #*   Bucle para Organizar Datos y Promedio de la Desviacion Estandar
                    for j in Intervals[f'Interval_{i}']:
                        aux = j[0]
                        aux = str(aux)
                        start = aux.find("'") + 1
                        end = aux.find("'", start)
                        val = aux[start:end]
                        if val:
                            val = float(val) / 1e+5
                            if val >= Weighted_Average:
                                Iterator_2 += 1
                                Standard_Desviation += val
                                
                    # Respuesta del Promedio de la Desviacion Estandar
                    Printabel_Standard_Desviation = str(round((Standard_Desviation / Iterator_2),2)) + " Mbps"
                    Global_Array.append(Weighted_Average)
                    Global_Weighted_Array += Weighted_Average
                    Global_Standard_Desviation += round((Standard_Desviation / Iterator_2),2)
                
                except:
                    minimun = 0
                    Printabel_Weighted_Average = 0
                    maximun = 0
                    Printabel_Standard_Desviation = 0
                    Global_Array.append(0)
                    Global_Weighted_Array += 0
                    Global_Standard_Desviation += 0
                    
                # Cambio de Datos en Tabla
                Principal_objects.Values_Interval[f'Value_{i+1}hr'].value = f"Resultados:\nValor Minimo: {minimun}\nPromedio Ponderado: {Printabel_Weighted_Average}\nValor Maximo: {maximun}\nDesviacion Estandar: {Printabel_Standard_Desviation}"
                
    try:            
        Iterator_3 = 0
        Global_Array = [i for i in Global_Array if i != 0]
        
        for i in Global_Array:
            if i > 0:
                Iterator_3 += 1
                
        Global_min = str(round(min(Global_Array),2)) + " Mbps"
        Global_max = str(round(max(Global_Array),2)) + " Mbps"
        Printabel_Global_Weighted_Average = str(round(Global_Weighted_Array / Iterator_3, 2)) + " Mbps"
        Printabel_Global_Standard_Desviation = str(round(Global_Standard_Desviation/ Iterator_3, 2)) + " Mbps"
    
    except:
        Global_min = 'No Data'
        Printabel_Global_Weighted_Average = "No Data"
        Global_max = 'No Data'
        Printabel_Global_Standard_Desviation = 'No Data'
                
    Principal_objects.Result_Label.value = f"Resultados Globales\nValor Minimo Global: {Global_min}\nPromedio Ponderado Global: {Printabel_Global_Weighted_Average}\nValor Maximo Global: {Global_max}\nDesviacion Estandar Global: {Printabel_Global_Standard_Desviation}"
    Principal_objects.Result_Table.data_row_max_height = 130
    page.update()

#?      ---------- Funcion de Recargar ----------
def Function_Reload(e,page:ft.Page):
    Principal_objects.Device_List.options.clear()
    Principal_objects.Item_List.options.clear()
    Configuration_objects.Device_list.options.clear()
    Configuration_objects.Items_List.options.clear()
    Function_Device_List(e = any, page= page)
    Configuration_Functions.Function_Device_List(e = any, page= page)
    page.update()
    
