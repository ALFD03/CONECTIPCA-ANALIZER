
#!  ---------- Librerias ----------

#?      ---------- Librerias de Directorios ----------
import sys
import os
#*  Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

#?      ---------- Librerias Principales ----------
import flet as ft

#!  ---------- Objetos ----------

#?      ---------- Lista de Dispositivos Agregados ----------
Device_list = ft.Dropdown(
    label= "Lista de Dispositivos",
    width=200,
)

#?      ---------- Opcion para Agregar Dispositivos ----------
Add_Device_Option = ft.IconButton(
    icon= ft.icons.ADD,   
    icon_color= ft.colors.GREEN
)

#*           ---------- Cuadro de Texto para Agregar Dispositivos ----------
Device_Name = ft.TextField(
    label= 'Nombre del Dispositivo',
    width= 500,
)

#*           ---------- Boton para Agregar Dispositivo ----------
Add_Device = ft.ElevatedButton(
    text= "Agregar Dispositivo",
    icon= ft.icons.CHECK,
    color= ft.colors.GREEN,
    icon_color= ft.colors.GREEN
)
#*           ---------- Boton para Cancelar el Agregado de Dispositivo ----------
Add_Device_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED,
)

#*          ---------- Dialogo de Alerta ----------
Add_Device_Dialog = ft.AlertDialog(
    title= ft.Text(
        value= "Agregar Dispositivo",
        size= 20
    ),
    content= ft.Column(
        controls=[
            Device_Name,
        ],
        height= 100,
    ),
    actions=[
        Add_Device,
        Add_Device_Cancel
    ],
    actions_alignment= ft.MainAxisAlignment.END
)

#?      ---------- Lista de Items de Dispositivos ----------
Items_List = ft.Dropdown(
    label= "Lista de Items",
    width=500,
)

#?      ---------- Opciones para Agregar Item ----------
Add_Item_Option = ft.IconButton(
    icon= ft.icons.ADD,
    icon_color= ft.colors.GREEN
)

#*           ---------- Cuadro de texto de Nombre de Item ----------
Item_Name = ft.TextField(
    width= 500,
    label= "Nombre del Item"
)
#*           ---------- Cuadro de Texto para Codigo de Item ----------
Item_Code = ft.TextField(
    width=80,
    label= "Codigo"
)
#*           ---------- Radio Buttons para Tipo de Item
Interface = 1
Queue = 0
Item_Type = ft.RadioGroup(
    content= ft.Row(
        controls=
            [
                ft.Radio(
                    label='Interface',
                    value= Interface
                ),
                ft.Radio(
                    label='Queue',
                    value= Queue
                ),
            ]
        )
)

#*           ---------- Boton para Agregar item ----------
Add_Item = ft.ElevatedButton(
    text= "Agregar Item",
    icon= ft.icons.CHECK,
    color= ft.colors.GREEN,
    icon_color= ft.colors.GREEN
)

#*           ---------- Boton para Cancelar el Agregado de Item ----------
Add_Item_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED,
)

#*          ---------- Dialogo de Alerta ----------
Add_Item_Dialog = ft.AlertDialog(
    title= ft.Column(
        [ft.Text(
            value= "Agregar Item",
            size= 20
        )]
    ),
    content= ft.Column(
        controls= [
            Item_Name,
            Device_list,
            Item_Code,
            Item_Type,
        ],
        height= 200
    ),
    actions= [
        Add_Item,
        Add_Item_Cancel
    ],
    actions_alignment= ft.MainAxisAlignment.END
)

#?      ---------- Opciones para Editar Dispositivo ----------
Edit_Device_Option = ft.IconButton(
    icon= ft.icons.EDIT,
    icon_color= ft.colors.BLUE
)

#*           ---------- Boton para Editar Dispositivo ----------
Edit_Device = ft.ElevatedButton(
    text= "Editar Dispositivo",
    icon= ft.icons.CHECK,
    color= ft.colors.GREEN,
    icon_color= ft.colors.GREEN,
)

#*           ---------- Boton para Cancelar el Agregado de Dispositivo ----------
Edit_Device_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED
)

#*          ---------- Dialogo de Alerta ----------
Edit_Device_Dialog = ft.AlertDialog(
    title= ft.Column([
        ft.Text(
            value='Editar Dispositivo',
            size=20
        )
    ]),
    content=(
        ft.Column(
            controls=[
                Device_list,
                Device_Name
            ],
            height=150
        )
    ),
    actions=[
        Edit_Device,
        Edit_Device_Cancel
    ],
    actions_alignment= ft.MainAxisAlignment.END
)

#?      ---------- Opciones para editar item ----------
Edit_Item_Option = ft.IconButton(
    icon= ft.icons.EDIT,
    icon_color= ft.colors.BLUE
)

#*           ---------- Editar Item ----------
Edit_Item = ft.ElevatedButton(
    text= "Editar Item",
    icon= ft.icons.CHECK,
    color= ft.colors.GREEN,
    icon_color= ft.colors.GREEN
)

#*           ---------- Cancelar Editar Item ----------
Edit_Item_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED
)

#*          ---------- Dialogo de Alerta ----------
Edit_Item_Dialog = ft.AlertDialog(
    title= ft.Column([
        ft.Text(
            value='Editar Item',
            size=20
        )
    ]),
    content=ft.Column(
        controls=[
            Device_list,
            Items_List,
            Item_Name,
            Item_Code,
            Item_Type
        ],
        height=300
    ),
    actions=[
        Edit_Item,
        Edit_Item_Cancel
    ],
    actions_alignment=ft.MainAxisAlignment.END
)

#?      ---------- Borrar Dispositivo ----------
Delete_Device_Option = ft.IconButton(
    icon= ft.icons.DELETE,
    icon_color= ft.colors.RED
)

#*           ---------- Eliminar Dispositivo ----------
Delete_Device = ft.ElevatedButton(
    text= "Borrar Dispositivo",
    icon= ft.icons.DELETE,
    bgcolor= ft.colors.RED,
    color= ft.colors.WHITE,
    icon_color= ft.colors.WHITE
)
#*           ---------- Cancelar Borrar Dispositivo ----------
Delete_Device_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED,
)

#*          ---------- Dialogo de Alerta ----------
Delete_Device_Dialog = ft.AlertDialog(
    title= ft.Column([
        ft.Text(
            value='Borrar Dispositivo',
            size=20
        )
    ]),
    content=(
        ft.Column(
            controls=[
                Device_list
            ],
            height=100
        )
    ),
    actions=[
        Delete_Device,
        Delete_Device_Cancel
    ],
    actions_alignment= ft.MainAxisAlignment.END
)

#*      ---------- Opciones Para Eliminar Item ----------
Delete_Item_Option = ft.IconButton(
    icon= ft.icons.DELETE,
    icon_color= ft.colors.RED
)

#*      ---------- Borrar Item ----------
Delete_Item = ft.ElevatedButton(
    text= "Borrar Item",
    icon= ft.icons.DELETE,
    bgcolor= ft.colors.RED,
    color= ft.colors.WHITE,
    icon_color= ft.colors.WHITE
)

#*      ---------- Cancelar Borrar Item ----------
Delete_Item_Cancel = ft.ElevatedButton(
    text= 'Cancelar',
    icon= ft.icons.CANCEL,
    color= ft.colors.RED,
    icon_color= ft.colors.RED,
)

#*          ---------- Dialogo de Alerta ----------
Delete_Item_Dialog = ft.AlertDialog(
    title= ft.Column([
        ft.Text(
            value='Borrar Item',
            size=20
        )
    ]),
    content=(
        ft.Column(
            controls=[
                Device_list,
                Items_List
            ],
            height=100
        )
        ),
    actions=[
        Delete_Item,
        Delete_Item_Cancel
    ],
    actions_alignment= ft.MainAxisAlignment.END
)