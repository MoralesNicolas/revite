import flet as ft


def nav_bar(page: ft.Page, on_reservar=None, on_crear_usuario=None, on_ver_reservas=None):
    nav = ft.Container(
        content=ft.Row(
            controls=[
                ft.TextButton("Reservar", on_click=on_reservar, style=ft.TextStyle(color= ft.Colors.WHITE)),
                ft.TextButton("Crear Usuario", on_click=on_crear_usuario, style=ft.TextStyle(color= ft.Colors.WHITE)),
                ft.TextButton("Ver reservas", on_click=on_ver_reservas, style=ft.TextStyle(color= ft.Colors.WHITE))
            ],
            spacing=10,
        ),
        bgcolor=ft.Colors.BLUE_GREY_700,
        padding=10,
        border_radius=8,
        shadow=ft.BoxShadow(blur_radius=6, color=ft.Colors.BLACK54),
    )
    return nav