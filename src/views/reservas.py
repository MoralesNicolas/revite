import flet as ft
import json
import os

ARCHIVO = "src/data/reservas.json"


def cargar_reservas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, encoding="utf-8") as f:
            try:
                return json.load(f)
            except:
                return []
    return []


def eliminar_reserva(indice):
    reservas = cargar_reservas()
    if 0 <= indice < len(reservas):
        reservas.pop(indice)
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(reservas, f, ensure_ascii=False, indent=2)

COLORES_SECTOR = {
    "Sector1": ft.Colors.CYAN_400,
    "Sector2": ft.Colors.AMBER_400,
    "Sector3": ft.Colors.GREEN_400,
    "Sector4": ft.Colors.PURPLE_300,
    "Sector5": ft.Colors.ORANGE_400,
}




def _badge(icono, texto, color_icono, **kwargs):
    return ft.Container(
        padding=ft.padding.symmetric(horizontal=9, vertical=5),
        border_radius=20,
        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.WHITE),
        content=ft.Row(
            spacing=5,
            controls=[
                ft.Icon(icono, size=12, color=color_icono),
                ft.Text(texto, size=11, color=ft.Colors.WHITE70, weight="w500"),
            ],
        ),
        **kwargs
    )

def reserva_card(page, indice, datos, recargar):
    carro   = datos.get("carro",   "—")
    nombre  = datos.get("nombre",  "—")
    horario = datos.get("horario", "—")
    sector  = datos.get("sector",  "—")
    maleta  = "Con maleta" if datos.get("maleta") else "Sin maleta"
    acento  = COLORES_SECTOR.get(sector, ft.Colors.BLUE_300)

    def eliminar(e):
        eliminar_reserva(indice)
        recargar()

    barra_lateral = ft.Container(
        width=4,
        border_radius=ft.border_radius.only(top_left=12, bottom_left=12),
        bgcolor=acento,
    )

    num_badge = ft.Container(
        padding=ft.padding.symmetric(horizontal=8, vertical=2),
        border_radius=20,
        bgcolor=ft.Colors.with_opacity(0.15, acento),
        content=ft.Text(f"#{indice + 1}", size=10, color=acento, weight="bold"),
    )

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.DIRECTIONS_CAR_ROUNDED, color=acento, size=18),
                    ft.Text(carro, size=15, weight="bold", color=ft.Colors.WHITE),
                ],
            ),
            num_badge,
        ],
    )

    nombre_row = ft.Row(
        spacing=6,
        controls=[
            ft.Icon(ft.Icons.PERSON_OUTLINE_ROUNDED, size=13, color=ft.Colors.LIGHT_BLUE_300),
            ft.Text(nombre, size=13, color=ft.Colors.WHITE, weight="w500"),
        ],
    )

    badges = ft.Row(
        spacing=6,
        wrap=True,
        controls=[
            _badge(ft.Icons.SCHEDULE_ROUNDED,    horario, ft.Colors.ORANGE_300),
            _badge(ft.Icons.LOCATION_ON_ROUNDED, sector,  acento),
            _badge(ft.Icons.BACKPACK_ROUNDED,    maleta,  ft.Colors.BROWN_200),
        ],
    )

    footer = ft.Row(
        alignment=ft.MainAxisAlignment.END,
        controls=[
            ft.TextButton(
                content=ft.Row(
                    spacing=4,
                    controls=[
                        ft.Icon(ft.Icons.DELETE_OUTLINE_ROUNDED, size=14, color=ft.Colors.RED_300),
                        ft.Text("Eliminar", size=11, color=ft.Colors.RED_300),
                    ],
                ),
                on_click=eliminar,
            ),
        ],
    )

    cuerpo = ft.Container(
        expand=True,
        padding=ft.padding.symmetric(horizontal=14, vertical=12),
        content=ft.Column(
            spacing=10,
            controls=[
                header,
                ft.Divider(height=1, color=ft.Colors.with_opacity(0.08, ft.Colors.WHITE)),
                nombre_row,
                badges,
                ft.Divider(height=1, color=ft.Colors.with_opacity(0.08, ft.Colors.WHITE)),
                footer,
            ],
        ),
    )

    return ft.Container(
        border_radius=12,
        bgcolor=ft.Colors.BLUE_GREY_900,
        border=ft.border.all(1, ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=0,
            color=ft.Colors.BLACK26,
            offset=ft.Offset(0, 4),
        ),
        content=ft.Row(
            spacing=0,
            controls=[barra_lateral, cuerpo],
        ),
    )

def _empty_state():
    return ft.Container(
        expand=True,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.EVENT_BUSY_ROUNDED, size=52, color=ft.Colors.BLUE_GREY_500),
                ft.Text("Sin reservas aun", size=15, color=ft.Colors.BLUE_GREY_300, weight="w500"),
                ft.Text("Las reservas apareceran aqui", size=12, color=ft.Colors.BLUE_GREY_500),
            ],
        ),
    )


def reserva_ui(page: ft.Page):

    conteo_txt = ft.Text("", size=12, color=ft.Colors.WHITE70, weight="w500")

    grid = ft.GridView(
        expand=True,
        max_extent=320,
        spacing=14,
        run_spacing=14,
    )

    def recargar():
        grid.controls.clear()
        reservas = cargar_reservas()

        if not reservas:
            grid.controls.append(_empty_state())
            conteo_txt.value = "0 reservas"
        else:
            for i, r in enumerate(reservas):
                grid.controls.append(reserva_card(page, i, r, recargar))
            n = len(reservas)
            conteo_txt.value = f"{n} reserva{'s' if n != 1 else ''}"

        page.update()

    recargar()

    cabecera = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                spacing=2,
                controls=[
                    ft.Text("Mis Reservas", size=26, weight="bold", color=ft.Colors.WHITE),
                    ft.Text(
                        "Gestiona y visualiza tus reservas activas",
                        size=12,
                        color=ft.Colors.BLUE_GREY_300,
                    ),
                ],
            ),
            ft.Container(
                padding=ft.padding.symmetric(horizontal=14, vertical=7),
                border_radius=20,
                bgcolor=ft.Colors.BLUE_GREY_700,
                border=ft.border.all(1, ft.Colors.BLUE_GREY_500),
                content=ft.Row(
                    spacing=7,
                    controls=[
                        ft.Icon(ft.Icons.BOOKMARK_OUTLINE_ROUNDED, size=14, color=ft.Colors.CYAN_300),
                        conteo_txt,
                    ],
                ),
            ),
        ],
    )

    return ft.Column(
        expand=True,
        spacing=16,
        controls=[
            cabecera,
            ft.Divider(color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE), height=1),
            ft.Container(
                expand=True,
                padding=14,
                border_radius=14,
                bgcolor=ft.Colors.BLUE_GREY_800,
                border=ft.border.all(1, ft.Colors.with_opacity(0.07, ft.Colors.WHITE)),
                content=grid,
            ),
        ],
    )