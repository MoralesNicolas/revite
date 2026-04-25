import flet as ft
import json
import os


def reserva_card(page, carro, hora, sector, i, maleta,nombre):
    page.update()

    def eliminar_reserva(e):
        index = e.control.data
        archivo = "src/data/reservas.json"
        reservas = []
        if os.path.exists(archivo):
            with open(archivo, "r", encoding="utf-8") as f:
                try:
                    reservas = json.load(f)
                except (json.JSONDecodeError, ValueError):
                    reservas = []
        if 0 <= index < len(reservas):
            reservas.pop(index)
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(reservas, f, ensure_ascii=False, indent=2)

    return ft.Container(
        padding=15,
        border_radius=18,
        bgcolor=ft.Colors.BLUE_GREY_900,
        shadow=ft.BoxShadow(
            blur_radius=12,
            spread_radius=1,
            color=ft.Colors.BLACK26,
            offset=ft.Offset(0, 4),
        ),
        content=ft.Row(
            alignment="spaceBetween",
            vertical_alignment="center",
            controls=[
                ft.Column(
                    spacing=5,
                    controls=[
                        ft.Row(
                            spacing=8,
                            controls=[
                                ft.Icon(ft.Icons.DIRECTIONS_CAR, color=ft.Colors.BLUE_300),
                                ft.Text(carro, size=18, weight="bold", color=ft.Colors.WHITE),
                            ],
                        ),
                        ft.Row(
                            spacing=15,
                            controls=[
                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.ACCESS_TIME, size=16, color=ft.Colors.ORANGE_300),
                                        ft.Text(nombre, size=13, color=ft.Colors.WHITE70),
                                    ],
                                ),
                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.ACCESS_TIME, size=16, color=ft.Colors.ORANGE_300),
                                        ft.Text(hora, size=13, color=ft.Colors.WHITE70),
                                    ],
                                ),
                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.LOCATION_ON, size=16, color=ft.Colors.GREEN_300),
                                        ft.Text(sector, size=13, color=ft.Colors.WHITE70),
                                    ],
                                ),
                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.BACKPACK, size=16, color=ft.Colors.BROWN_300),
                                        ft.Text(maleta, size=13, color=ft.Colors.WHITE70),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE_OUTLINE,
                    icon_color=ft.Colors.RED_300,
                    tooltip="Eliminar reserva",
                    on_click=eliminar_reserva,
                    data=i,
                ),
            ],
        ),
    )


def reserva_ui(page: ft.Page):
    page.update()
    page.title = "Mis Reservas"
    page.padding = 20
    page.scroll = "auto"

    reservas_ui = []
    archivo = "src/data/reservas.json"
    if os.path.exists(archivo):
        with open(archivo, encoding="utf-8") as f:
            try:
                lista = json.load(f)
            except (json.JSONDecodeError, ValueError):
                lista = []
        for i, r in enumerate(lista):
            maleta_texto = "Tiene maleta" if r.get("maleta") else "No tiene maleta"
            reservas_ui.append(
                reserva_card(page, r["carro"], r["horario"], r["sector"], i, maleta_texto, r["nombre"])
            )

    return ft.Column(
        expand=True,
        spacing=20,
        controls=[
            ft.Column(
                spacing=5,
                controls=[
                    ft.Text(" Mis Reservas", size=32, weight="bold", color=ft.Colors.WHITE),
                    ft.Text("Gestiona tus reservas", size=14, color=ft.Colors.WHITE70),
                ],
            ),
            ft.Divider(color=ft.Colors.BLUE_GREY_400),
            ft.Container(
                expand=True,
                padding=15,
                border_radius=15,
                bgcolor=ft.Colors.BLUE_GREY_700,
                content=ft.GridView(
                    spacing=15,
                    scroll="auto",
                    controls=reservas_ui,
                    run_spacing=15,
                    max_extent=400,
                    
                    
                ),
            ),
        ],
    )
