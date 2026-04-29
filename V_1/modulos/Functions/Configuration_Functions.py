
#!  ---------- Librerias ----------

#?      ---------- Librerias de Directorios ----------
import sys
import os
#*  Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

#?      ---------- Librerias Principales ----------
import flet as ft
from Data_Bases.Data_Bases import psql
from modulos.objects import Configuration_objects
from modulos.Functions.Principal_Functions import Function_Reload

#!  ---------- Funciones de Pagina de Configuracion ----------

#?      ---------- Funcion de Lista de Dispositivo ----------
def Function_Device_List (e,page: ft.Page):
    Configuration_objects.Device_list.options.clear()
    with psql.cursor() as cursor_2:
        cursor_2.execute("SELECT * FROM devices;")
        devices = cursor_2.fetchall()
    for i in devices:
        Configuration_objects.Device_list.options.append(ft.dropdown.Option(i[0]))
    page.update()
    
#?      ---------- Funcion de Lista de Items ----------
def Function_Item_List(e,page:ft.Page):
    Configuration_objects.Items_List.options.clear()
    with psql.cursor() as cursor:
        cursor.execute("SELECT item_name FROM public.items WHERE device_name = %s;",(Configuration_objects.Device_list.value,))
        items = cursor.fetchall()
    for i in items:
        Configuration_objects.Items_List.options.append(ft.dropdown.Option(i[0]))
    page.update()
    
def Function_Item_List_Change(e,page:ft.Page):
    with psql.cursor() as cursor:
        cursor.execute("SELECT item_name from public.items WHERE item_name = %s",(Configuration_objects.Items_List.value,))
        item_name = cursor.fetchone()
    with psql.cursor() as cursor:
        cursor.execute("SELECT item_code from public.items WHERE item_name = %s",(Configuration_objects.Items_List.value,))
        item_code = cursor.fetchone()
    with psql.cursor() as cursor:
        cursor.execute("SELECT item_type from public.items WHERE item_name = %s",(Configuration_objects.Items_List.value,))
        item_type = cursor.fetchone()
    item_name = str(item_name)
    item_name = item_name[item_name.find("'")+1:item_name.find("'",item_name.find("'")+1)]
    item_code = str(item_code)
    item_code = int(item_code[item_code.find("(")+1:item_code.find(",",item_code.find("(")+1)])
    item_type = str(item_type)
    item_type = int(item_type[item_type.find("(")+1:item_type.find(",",item_type.find("(")+1)])
    Configuration_objects.Item_Name.value = item_name
    Configuration_objects.Item_Code.value = item_code
    if item_type == 1:
        Configuration_objects.Item_Type.value = Configuration_objects.Interface
    else:
        Configuration_objects.Item_Type.value = Configuration_objects.Queue

    page.update()
    
#?      ---------- Opciones para Agregar Dispositivos ----------
def Function_Add_Device_Option(e,page: ft.Page):
    page.overlay.append(Configuration_objects.Add_Device_Dialog)
    Configuration_objects.Add_Device_Dialog.open = True
    Configuration_objects.Device_Name.value = None
    page.update()
    
    
def Function_Add_Device_Cancel(e,page: ft.Page):
    Configuration_objects.Add_Device_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Add_Device (e, page: ft.Page):
    with psql.cursor() as cursor_1:
        cursor_1.execute("INSERT INTO devices (device_name) VALUES (%s);",(Configuration_objects.Device_Name.value,))
    Configuration_objects.Add_Device_Dialog.open = False
    psql.commit()
    Function_Device_List(e= any, page= page)
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
#?      ---------- Opciones para agregar Items ---------- 
def Function_Add_Item_Option (e,page: ft.Page):
    Configuration_objects.Add_Item_Dialog.open = True
    Configuration_objects.Item_Name.value = None
    Configuration_objects.Item_Code.value = None
    Configuration_objects.Item_Type.value = None
    Configuration_objects.Device_list.value = None
    page.overlay.append(Configuration_objects.Add_Item_Dialog)
    page.update()
    
def Function_Add_Item_Cancel (e, page: ft.Page):
    Configuration_objects.Add_Item_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Add_Item (e,page: ft.Page):
    with psql.cursor() as cursor_3:
        cursor_3.execute("INSERT INTO public.items (item_name,device_name,item_code,item_type) VALUES (%s,%s,%s,%s);", (Configuration_objects.Item_Name.value,Configuration_objects.Device_list.value,Configuration_objects.Item_Code.value,Configuration_objects.Item_Type.value))
    psql.commit()
    Configuration_objects.Add_Item_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
#?      ---------- Opciones para Editar Dispositivos ----------
def Function_Edit_Device_Option(e,page: ft.Page):
    Configuration_objects.Edit_Device_Dialog.open = True
    Configuration_objects.Device_Name.value = None
    Configuration_objects.Device_list.value = None
    page.overlay.append(Configuration_objects.Edit_Device_Dialog)
    page.update()
    
def Function_Edit_Device_Cancel (e, page: ft.Page):
    Configuration_objects.Edit_Device_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Edit_Device (e,page: ft.Page):
    with psql.cursor() as cursor_4:
        cursor_4.execute("UPDATE devices SET device_name = %s WHERE device_name = %s;", (Configuration_objects.Device_Name.value,Configuration_objects.Device_list.value))
        cursor_4.execute("UPDATE items SET device_name = %s WHERE device_name = %s;", (Configuration_objects.Device_Name.value,Configuration_objects.Device_list.value))
    Configuration_objects.Edit_Device_Dialog.open = False
    psql.commit()
    Function_Device_List(e,page)
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
#?      ---------- Opciones para Editar Items ----------
def Functions_Edit_Item_Option (e,page:ft.Page):
    Function_Device_List(e,page)
    Configuration_objects.Edit_Item_Dialog.open = True
    Configuration_objects.Item_Name.value = None
    Configuration_objects.Item_Code.value = None
    Configuration_objects.Item_Type.value = None
    Configuration_objects.Items_List.value = None
    Configuration_objects.Device_list.value = None
    page.overlay.append(Configuration_objects.Edit_Item_Dialog)
    Function_Reload(e=any,page=page)
    page.update()
    
def Function_Edit_Item_Cancel (e,page: ft.Page):
    Configuration_objects.Edit_Item_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Edit_Item (e,page:ft.Page):
    with psql.cursor() as cursor:
        cursor.execute("UPDATE items SET item_name = %s, item_code = %s, item_type = %s WHERE item_name = %s ",(Configuration_objects.Item_Name.value,Configuration_objects.Item_Code.value,Configuration_objects.Item_Type.value,Configuration_objects.Items_List.value))
    psql.commit()
    Function_Item_List(e,page)
    Configuration_objects.Edit_Item_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
#?      ---------- Opciones Para Eliminar Dispositivos ----------
def Function_Delete_Device_Option(e,page:ft.Page):
    Configuration_objects.Delete_Device_Dialog.open = True
    Configuration_objects.Device_list.value = None
    page.overlay.append(Configuration_objects.Delete_Device_Dialog)
    page.update()

def Function_Delete_Device_Cancel(e,page:ft.Page):
    Configuration_objects.Delete_Device_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Delete_Device(e,page:ft.Page):
    with psql.cursor() as cursor:
        cursor.execute("DELETE FROM devices WHERE device_name = %s",(Configuration_objects.Device_list.value,))
        cursor.execute("DELETE FROM items WHERE device_name = %s",(Configuration_objects.Device_list.value,))
    psql.commit()
    Function_Device_List(e,page)
    Configuration_objects.Delete_Device_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
#?      ---------- Funciones Para Eliminar Items ----------
def Function_Delete_Item_Option (e, page: ft.Page):
    Configuration_objects.Delete_Item_Dialog.open = True
    Configuration_objects.Items_List.value = None
    Configuration_objects.Device_list.value = None
    page.overlay.append(Configuration_objects.Delete_Item_Dialog)
    page.update()
    
def Function_Delete_Item_Cancel (e,page:ft.page):
    Configuration_objects.Delete_Item_Dialog.open = False
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()
    
def Function_Delete_Item(e,page:ft.Page):
    with psql.cursor() as cursor:
        cursor.execute("DELETE FROM items WHERE item_name = %s",(Configuration_objects.Items_List.value,))
    psql.commit()
    Function_Item_List(e,page)
    Configuration_objects.Delete_Item_Dialog.open = False 
    Function_Reload(e=any,page=page)
    page.update()
    page.overlay.clear()