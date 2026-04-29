
#!  ---------- Librerias ----------
#?  ---------- Librerias de Directorios ----------
import sys
import os
#* Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
current_dir = os.path.dirname(__file__)
Image_Logo =  os.path.abspath(os.path.join(current_dir, "../../images/Logo_Secundario.png"))

#?  ---------- Librerias Principales ----------
import flet as ft
import datetime as dt

#!  ---------- Objetos ----------

#?      ---------- Nombre de Programa ----------
Name_Label = ft.Text(
    value= "CONECTIPCA ANALIZER v3",
    size= 26,
    text_align= "CENTER",
    color= ft.colors.WHITE
)

#?      ---------- Logo ----------
logo = ft.Image(src= Image_Logo, height= 80, width=150,)

#?      ---------- Lista de Dispositivos ----------
Device_List = ft.Dropdown(
    label="Lista de Dispositivos",
    alignment= ft.alignment.center,
    width= 400,
)

#?      ---------- Lista de Items ----------
Item_List = ft.Dropdown(
    label= "Lista de Items",
    alignment= ft.alignment.center,
    width= 400,
)

#?      ---------- Selecionador de Fecha ----------

Date = ft.TextField(
    label= "Fecha" ,
    width=250,
    text_align=ft.TextAlign.CENTER,
    text_size=20,
    hint_text='Presionea Enter para Ver Calendario',
    hint_style= ft.TextStyle(size=14),
)
Date_Picker = ft.DatePicker(
    first_date= dt.date(year= 2024, month= 1, day=1),
    last_date= dt.date(year=2050, month= 12, day=31),
)
#?      ---------- Boton de Inicio ----------
Start_Analizer = ft.ElevatedButton(
    text= "Inicio",
    disabled= True,

)

#?      ---------- Label de Respuesta ----------
Result_Label = ft.Text(
    value= "Tabla de Datos",
    size= "20",
    text_align= "CENTER"
)

#?      ---------- Variables para Respuestas ----------
Values_Interval = {
    'Value_1hr' : ft.Text(' '),
    'Value_2hr' : ft.Text(' '),
    'Value_3hr' : ft.Text(' '),
    'Value_4hr' : ft.Text(' '),
    'Value_5hr' : ft.Text(' '),
    'Value_6hr' : ft.Text(' '),
    'Value_7hr' : ft.Text(' '),
    'Value_8hr' : ft.Text(' '),
    'Value_9hr' : ft.Text(' '),
    'Value_10hr' : ft.Text(' '),
    'Value_11hr' : ft.Text(' '),
    'Value_12hr' : ft.Text(' '),
    'Value_13hr' : ft.Text(' '),
    'Value_14hr' : ft.Text(' '),
    'Value_15hr' : ft.Text(' '),
    'Value_16hr' : ft.Text(' '),
    'Value_17hr' : ft.Text(' '),
    'Value_18hr' : ft.Text(' '),
    'Value_19hr' : ft.Text(' '),
    'Value_20hr' : ft.Text(' '),
    'Value_21hr' : ft.Text(' '),
    'Value_22hr' : ft.Text(' '),
    'Value_23hr' : ft.Text(' '),
    'Value_24hr' : ft.Text(' ')
}

#?      ---------- Celdas de Guia ----------
Result_Cell1=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_1hr']),
        ft.DataCell(Values_Interval['Value_2hr']),
        ft.DataCell(Values_Interval['Value_3hr']),
        ft.DataCell(Values_Interval['Value_4hr']),
        ],
)

Result_Cell2=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_5hr']),
        ft.DataCell(Values_Interval['Value_6hr']),
        ft.DataCell(Values_Interval['Value_7hr']),
        ft.DataCell(Values_Interval['Value_8hr']),
        ],
)
Result_Cell3=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_9hr']),
        ft.DataCell(Values_Interval['Value_10hr']),
        ft.DataCell(Values_Interval['Value_11hr']),
        ft.DataCell(Values_Interval['Value_12hr']),
        ],
)

Result_Cell4=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_13hr']),
        ft.DataCell(Values_Interval['Value_14hr']),
        ft.DataCell(Values_Interval['Value_15hr']),
        ft.DataCell(Values_Interval['Value_16hr']),
        
        ],
)

Result_Cell5=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_17hr']),
        ft.DataCell(Values_Interval['Value_18hr']),
        ft.DataCell(Values_Interval['Value_19hr']),
        ft.DataCell(Values_Interval['Value_20hr']),
        ],
)
Result_Cell6=ft.DataRow(
    cells = [
        ft.DataCell(Values_Interval['Value_21hr']),
        ft.DataCell(Values_Interval['Value_22hr']),
        ft.DataCell(Values_Interval['Value_23hr']),
        ft.DataCell(Values_Interval['Value_24hr']),
        ],
)


#?      ---------- Tabla de Resultados ----------
Result_Table = ft.DataTable(
    #*       ---------- Columnas ----------
    columns=[
        ft.DataColumn(ft.Text("00:00 - 00:59")),
        ft.DataColumn(ft.Text("01:00 - 01:59")),
        ft.DataColumn(ft.Text("02:00 - 02:59")),
        ft.DataColumn(ft.Text("03:00 - 03:59")),
    ],
    #*       ---------- Filas ----------
    rows=[
        Result_Cell1,
        ft.DataRow(
            cells= [
                ft.DataCell(ft.Text("04:00 - 04:59")),
                ft.DataCell(ft.Text("05:00 - 05:59")),
                ft.DataCell(ft.Text("06:00 - 06:59")),
                ft.DataCell(ft.Text("07:00 - 07:59")),
                
            ],
        ),
        Result_Cell2,
        ft.DataRow(
            cells= [
                ft.DataCell(ft.Text("08:00 - 08:59")),
                ft.DataCell(ft.Text("09:00 - 09:59")),
                ft.DataCell(ft.Text("10:00 - 10:59")),
                ft.DataCell(ft.Text("11:00 - 11:59")),
            ]
        ),
        Result_Cell3,
        ft.DataRow(
            cells= [
                ft.DataCell(ft.Text("12:00 - 12:59")),
                ft.DataCell(ft.Text("13:00 - 13:59")),
                ft.DataCell(ft.Text("14:00 - 14:59")),
                ft.DataCell(ft.Text("15:00 - 15:59")),
            ]
        ),
        Result_Cell4,
        ft.DataRow(
            cells= [
                ft.DataCell(ft.Text("16:00 - 16:59")),
                ft.DataCell(ft.Text("17:00 - 17:59")),
                ft.DataCell(ft.Text("18:00 - 18:59")),
                ft.DataCell(ft.Text("19:00 - 19:59")),
            ]
        ),
        Result_Cell5,
        ft.DataRow(
            cells= [
                ft.DataCell(ft.Text("20:00 - 20:59")),
                ft.DataCell(ft.Text("21:00 - 21:59")),
                ft.DataCell(ft.Text("22:00 - 22:59")),
                ft.DataCell(ft.Text("23:00 - 23:59")),
            ]
        ),
        Result_Cell6,
    ],
    column_spacing= 100,
    border= ft.border.all(color=ft.colors.BLACK),    
)

#?      ---------- Boton de Menu Configuracion ----------
Configuration_Button_Main_Page = ft.PopupMenuButton(
    icon= ft.icons.SETTINGS,
    icon_color= ft.colors.GREY,
    bgcolor= ft.colors.WHITE
)