
#!  ---------- Librerias ----------

#?      ---------- Librerias de Directorios
"""import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))"""

#?      ---------- Librerias Principales ----------
import flet as ft
from modulos.objects import Configuration_objects 
from modulos.Functions import Configuration_Functions
from modulos.objects import Principal_objects
from modulos.Functions import Principal_Functions

#!  ---------- Principal ----------

def main(page:ft.Page):
    page.scroll = ft.ScrollMode.ALWAYS
    page.window.width = 1600
    page.window.height = 900
    page.appbar = ft.AppBar(
        leading= Principal_objects.logo,
        title= Principal_objects.Name_Label,
        center_title= True,
        leading_width= 80,
        toolbar_height=80,
        bgcolor= '#23254f',
        actions= [
            ft.SubmenuButton(
                controls=[
                    ft.SubmenuButton(
                        content=ft.Text('Devices',size=16),
                        controls=[
                            Configuration_objects.Add_Device_Option,
                            Configuration_objects.Edit_Device_Option,
                            Configuration_objects.Delete_Device_Option
                        ],
                        height=50,
                    ),
                    ft.SubmenuButton(
                        content=ft.Text('Items',size=16),
                        controls=[
                            Configuration_objects.Add_Item_Option,
                            Configuration_objects.Edit_Item_Option,
                            Configuration_objects.Delete_Item_Option
                        ],
                        height=50
                    )
                ],
                content= ft.Icon(ft.icons.MENU,ft.colors.WHITE),
            )
        ]
    )
  
    page.theme_mode = ft.ThemeMode.LIGHT
    
    #   ---------- Asignacion de Funciones ----------
    Principal_Functions.Function_Device_List(e = any, page= page)
    Configuration_Functions.Function_Device_List(e = any, page= page)
    Principal_objects.Device_List.on_change = lambda e: Principal_Functions.Function_Item_List(e,page)
    Principal_objects.Date.on_submit = lambda e: Principal_Functions.Function_Date(e,page)
    Principal_objects.Date_Picker.on_change = lambda e: Principal_Functions.Function_Date_Picker(e,page)
    Principal_objects.Start_Analizer.on_click = lambda e: Principal_Functions.Function_Start_Analizer(e,page)
    Configuration_objects.Add_Device_Option.on_click = lambda e: Configuration_Functions.Function_Add_Device_Option(e,page)
    Configuration_objects.Add_Device_Cancel.on_click = lambda e: Configuration_Functions.Function_Add_Device_Cancel(e,page)
    Configuration_objects.Add_Device.on_click = lambda e: Configuration_Functions.Function_Add_Device(e,page)
    Configuration_objects.Add_Item_Option.on_click = lambda e: Configuration_Functions.Function_Add_Item_Option(e,page)
    Configuration_objects.Add_Item_Cancel.on_click = lambda e: Configuration_Functions.Function_Add_Item_Cancel(e,page)
    Configuration_objects.Add_Item.on_click = lambda e: Configuration_Functions.Function_Add_Item(e,page)
    Configuration_objects.Edit_Device_Option.on_click = lambda e: Configuration_Functions.Function_Edit_Device_Option(e,page)
    Configuration_objects.Edit_Device.on_click = lambda e: Configuration_Functions.Function_Edit_Device(e,page)
    Configuration_objects.Edit_Device_Cancel.on_click = lambda e: Configuration_Functions.Function_Edit_Device_Cancel(e,page)
    Configuration_objects.Edit_Item_Option.on_click = lambda e: Configuration_Functions.Functions_Edit_Item_Option(e,page)
    Configuration_objects.Edit_Item.on_click = lambda e: Configuration_Functions.Function_Edit_Item(e,page)
    Configuration_objects.Edit_Item_Cancel.on_click = lambda e: Configuration_Functions.Function_Edit_Item_Cancel(e,page)
    Configuration_objects.Device_list.on_change = lambda e: Configuration_Functions.Function_Item_List(e,page)
    Configuration_objects.Items_List.on_change = lambda e: Configuration_Functions.Function_Item_List_Change(e,page)
    Configuration_objects.Delete_Device_Option.on_click = lambda e: Configuration_Functions.Function_Delete_Device_Option(e,page)
    Configuration_objects.Delete_Device_Cancel.on_click = lambda e: Configuration_Functions.Function_Delete_Device_Cancel(e,page)
    Configuration_objects.Delete_Device.on_click = lambda e: Configuration_Functions.Function_Delete_Device(e,page)
    Configuration_objects.Delete_Item_Option.on_click = lambda e: Configuration_Functions.Function_Delete_Item_Option(e,page)
    Configuration_objects.Delete_Item_Cancel.on_click = lambda e: Configuration_Functions.Function_Delete_Item_Cancel(e,page)
    Configuration_objects.Delete_Item.on_click = lambda e: Configuration_Functions.Function_Delete_Item(e,page)
    

    
    page.add(
        ft.Column([
            ft.Row(
                [
                    Principal_objects.Device_List,
                    Principal_objects.Item_List
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            ft.Row(
                [
                    Principal_objects.Date
                ],
                alignment= ft.MainAxisAlignment.CENTER    
            ),
            ft.Row(
                [
                    Principal_objects.Start_Analizer
                ],
                alignment= ft.MainAxisAlignment.CENTER
            ),
            ft.Row(
                [
                    Principal_objects.Result_Label
                ],
                alignment= ft.MainAxisAlignment.CENTER    
            ),
            ft.Row(
                [
                    ft.Divider(30)
                ]
            ),
            ft.Row(
                [
                    Principal_objects.Result_Table,
                        
                ],
                alignment= ft.MainAxisAlignment.CENTER
            ),
        ])
    )

ft.app(target=main)