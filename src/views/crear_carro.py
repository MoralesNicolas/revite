import flet as ft
import json
import os

HORARIOS = ["05:00", "05:30", "06:00"]


def crear_carro(page: ft.Page, data):
    page.title = "Registro de Vehiculo"
    page.bgcolor = ft.Colors.BLUE_GREY_900
    page.horizontal_alignment = "center"
    page.vertical_alignment = "center"

    placa = ft.TextField(
        hint_text="Placa",
        prefix_icon=ft.Icons.DIRECTIONS_CAR,
        border_radius=10,
        filled=True,
    )

    cupos = ft.TextField(
        hint_text="Cupos",
        prefix_icon=ft.Icons.PEOPLE,
        border_radius=10,
        filled=True,
        keyboard_type=ft.KeyboardType.NUMBER,
    )
    horarios = ft.RadioGroup(
        content=ft.Column(
            [
                ft.Radio(
                    value=d,
                    label=d,
                    label_style=ft.TextStyle(color=ft.Colors.WHITE),
                )
                for d in HORARIOS
            ]
        )
    )
    text_state = ft.Text(size=12, value="Rellena el formulario", color=ft.Colors.BLUE_GREY_400)

    def verificar(e):
        if placa.value == "" or cupos.value == "" or not horarios.value:
            text_state.color = ft.Colors.RED
            text_state.value = "Debes rellenar todos los campos"
            placa.border_color = ft.Colors.RED
            cupos.border_color = ft.Colors.RED
        else:
            data[placa.value] = {
                "puestos": int(cupos.value),
                "cupos": 0,
                "horario": horarios.value,
            }

            archivo = "src/data/carros.json"
            carros = []
            if os.path.exists(archivo):
                with open(archivo, "r", encoding="utf-8") as f:
                    try:
                        carros = json.load(f)
                    except (json.JSONDecodeError, ValueError):
                        carros = []
            carros.append({
                "placa": placa.value,
                "puestos": int(cupos.value),
                "cupos": 0,
                "horario": horarios.value,
            })
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(carros, f, ensure_ascii=False, indent=2)

            text_state.color = ft.Colors.GREEN
            text_state.value = "Guardado correctamente"
            placa.border_color = ft.Colors.GREEN
            cupos.border_color = ft.Colors.GREEN

        page.update()

    def hover(e):
        if e.data == True:
            boton.bgcolor = ft.Colors.BLUE
            boton.scale = 1.05
        elif e.data == False:
            boton.bgcolor = ft.Colors.GREEN_600
            boton.scale = 1
        page.update()

    boton = ft.ElevatedButton(
        "Guardar",
        bgcolor=ft.Colors.GREEN_600,
        color=ft.Colors.WHITE,
        width=200,
        height=45,
        on_click=verificar,
        on_hover=hover,
        icon=ft.Icons.SAVE,
        scale=1,
        animate_scale=5,
    )
    form = ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(ft.Icons.DIRECTIONS_CAR, size=50, color=ft.Colors.WHITE),
                ft.Text(
                    "Registra tu carro",
                    size=22,
                    weight="bold",
                    color=ft.Colors.WHITE,
                    text_align="center",
                ),
                placa,
                cupos,
                boton,
                horarios,
                text_state,
            ],
            alignment="center",
            horizontal_alignment="center",
            spacing=15,
        ),
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=15,
        padding=20,
        width=320,
        shadow=ft.BoxShadow(color=ft.Colors.BLACK54, blur_radius=15),
    )
    return form
