import flet as ft
from components import nav_bar
from views import crear_usuario
from views import crear_carro
from views import reservas
from models.clases import Clientes, Reservas
import json

HORARIOS = ["05:00", "05:30", "06:00"]
DESTINOS = ["Sector1", "Sector2", "Sector3", "Sector4", "Sector5"]


def contar_carro():
    conteo = {}
    try:
        with open("src/data/reservas.json", encoding="utf-8") as f:
            lista = json.load(f)
        for r in lista:
            placa = r["carro"]
            conteo[placa] = conteo.get(placa, 0) + 1
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return conteo


carros = {}
try:
    with open("src/data/carros.json", encoding="utf-8") as f:
        for fila in json.load(f):
            placa = fila["placa"]
            carros[placa] = {
                "puestos": int(fila["puestos"]),
                "activo": int(fila["cupos"]),
            }
except (FileNotFoundError, json.JSONDecodeError):
    pass

clientes = {}
try:
    with open("src/data/clientes.json", encoding="utf-8") as f:
        for fila in json.load(f):
            cedula = fila["cedula"]
            clientes[cedula] = Clientes(
                cedula,
                fila["nombre"],
                fila["foto"].replace("\\", "/"),
                fila["celular"],
                fila.get("maleta", False),
            )
except (FileNotFoundError, json.JSONDecodeError):
    pass

print(clientes)

C_TEXT_PRIMARY = ft.Colors.WHITE
C_TEXT_SECONDARY = ft.Colors.BLUE_GREY_200
C_BG_PAGE = ft.Colors.BLUE_GREY_900
C_BG_PANEL = ft.Colors.BLUE_GREY_800
C_BG_ELEVATED = ft.Colors.BLUE_GREY_700
C_BG_ACCENT = ft.Colors.BLUE_GREY_600
C_BORDER = ft.Colors.BLUE_GREY_900

MAIN_PANEL_HEIGHT = 420
carro = ""


def main(page: ft.Page):
    carro_seleccionado = None

    page.title = "Sistema de Reservas"
    page.window_width = 1400
    page.window_height = 900
    page.padding = 15
    page.bgcolor = C_BG_PAGE

    contenido = ft.Column()

    def mostrar_inicio(e):
        contenido.controls.clear()
        inicio()

    def ver_reservas(e):
        contenido.controls = [reservas.reserva_ui(page)]
        page.update()

    def agregar_carro(e, data):
        contenido.controls.clear()
        ui_crear_carro = crear_carro.crear_carro(page, carros)

        contenedor_centrado_carro = ft.Column(
            [ui_crear_carro],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

        contenido.controls.append(contenedor_centrado_carro)
        page.update()

    def mostrar_crear_usuario(e):
        contenido.controls.clear()
        ui_crear_usuario = crear_usuario.crear_usuario_ui(page, on_cancelar=mostrar_inicio)

        contenedor_centrado = ft.Column(
            [ui_crear_usuario],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

        contenido.controls.append(contenedor_centrado)
        page.update()

    page.add(
        nav_bar.nav_bar(
            page,
            on_reservar=mostrar_inicio,
            on_crear_usuario=mostrar_crear_usuario,
            on_ver_reservas=ver_reservas,
        ),
        contenido,
    )

    def inicio():
        contenido.controls.clear()

        horario_group = ft.RadioGroup(
            content=ft.Column(
                [
                    ft.Radio(
                        value=h,
                        label=h,
                        label_style=ft.TextStyle(color=ft.Colors.WHITE),
                    )
                    for h in HORARIOS
                ]
            )
        )

        horarios_panel = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Horarios", size=16, weight="bold", color=C_TEXT_PRIMARY),
                    horario_group,
                ],
                spacing=10,
            ),
            width=150,
            height=MAIN_PANEL_HEIGHT,
            padding=12,
            border_radius=10,
            bgcolor=C_BG_PANEL,
            border=ft.border.all(1, C_BORDER),
        )

        destino_group = ft.RadioGroup(
            content=ft.Column(
                [
                    ft.Radio(
                        value=d,
                        label=d,
                        label_style=ft.TextStyle(color=ft.Colors.WHITE),
                    )
                    for d in DESTINOS
                ]
            )
        )

        destinos_panel = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Destinos", size=16, weight="bold", color=C_TEXT_PRIMARY),
                    destino_group,
                ],
                spacing=10,
            ),
            expand=True,
            height=MAIN_PANEL_HEIGHT,
            padding=15,
            border_radius=10,
            bgcolor=C_BG_PANEL,
            border=ft.border.all(1, C_BORDER),
        )

        def seleccionar_carro(e):
            nonlocal carro_seleccionado

            if carro_seleccionado:
                carro_seleccionado.bgcolor = C_BG_ACCENT

            e.control.bgcolor = ft.Colors.GREEN_800
            carro_seleccionado = e.control

            print("Carro seleccionado", e.control.data)

        def eliminar_carro(placa):
            if placa in carros:
                del carros[placa]

        def limpiar(e):
            cedula.value = ""
            nombre.value = ""
            celular.value = ""
        def cerrar_banner(e,banner):
            banner.open = False
            page.update()
        def mostrar_error(msg):
            mostrar_baners(msg, ft.Colors.RED)
        def mostrar_exito(msg):
            mostrar_baners(msg, ft.Colors.GREEN)
        def mostrar_baners(msg,color):
            banner = ft.Banner(
                bgcolor=color,
                content=ft.Text(msg, color="white"),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: cerrar_banner(e,banner))
                ],
            )
    
            page.show_dialog(banner)
            banner.open = True
            page.update()
        def validar_reserva(func):
            def wrapper(e):
                nonlocal carro_seleccionado

                if not carro_seleccionado:
                    mostrar_error("Debes seleccionar un carro")
                    return

                if cedula.value not in clientes:
                    mostrar_error("Cliente no registrado")
                    return

                if not destino_group.value:
                    mostrar_error("Debes seleccionar un destino")
                    return

                if not horario_group.value:
                    mostrar_error("Debes seleccionar una hora")
                    return

                return func(e)

            return wrapper
        def validar_capacidad(func):
            def wrapper(e):
                nonlocal carro_seleccionado

                conteo = contar_carro()
                placa = carro_seleccionado.data

                if conteo.get(placa, 0) >= 4:
                    mostrar_error("Carro a maxima capacidad")
                    return

                return func(e)

            return wrapper
        @validar_capacidad
        @validar_reserva
        def reservar(e):
            nonlocal carro_seleccionado
            hora_seleccionada = horario_group.value
            cliente_obj = clientes[cedula.value]

            reserva_obj = Reservas(
                cliente_obj,
                destino_group.value,
                carro_seleccionado.data,
                hora_seleccionada,
                maleta.value,
            )

            reserva_obj.guardar_json("src/data/reservas.json")
            mostrar_exito("Mensaje guardado con exito")
            horario_group.value = None
            destino_group.value = None
            carro_seleccionado.bgcolor = C_BG_ACCENT
            carro_seleccionado = None

            limpiar(e)
            page.update()

        def mostrar_cliente(e):
            valor = e.control.value

            if valor in clientes:
                img_cliente.src = clientes[valor].get_foto()
                nombre.value = clientes[valor].get_nombre()
                celular.value = clientes[valor].get_celular()
                maleta.value = clientes[valor].get_maleta()
                maleta.update()
            else:
                img_cliente.src = "assets/default.png"

            page.update()

        carros_panel = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Carros", size=16, weight="bold", color=C_TEXT_PRIMARY),
                    ft.GridView(
                        expand=True,
                        runs_count=2,
                        max_extent=95,
                        spacing=10,
                        run_spacing=10,
                        controls=[
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.DIRECTIONS_CAR, size=28, color=C_TEXT_PRIMARY),
                                        ft.Text(c, size=11, weight="bold", color=C_TEXT_PRIMARY),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                bgcolor=C_BG_ACCENT,
                                border=ft.border.all(1, C_BORDER),
                                border_radius=8,
                                alignment=ft.Alignment.CENTER,
                                data=c,
                                on_click=seleccionar_carro,
                            )
                            for c in carros.keys()
                        ]
                        + [
                            ft.IconButton(
                                icon=ft.Icons.ADD,
                                bgcolor=ft.Colors.GREEN_800,
                                on_click=lambda e: agregar_carro(e, carros),
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                bgcolor=ft.Colors.RED,
                                on_click=lambda e: None,
                            ),
                        ],
                    ),
                ],
                spacing=10,
            ),
            width=260,
            height=MAIN_PANEL_HEIGHT,
            padding=15,
            border_radius=10,
            bgcolor=C_BG_PANEL,
            border=ft.border.all(1, C_BORDER),
        )

        area_izquierda = ft.Row([horarios_panel, destinos_panel, carros_panel], expand=True)

        cedula = ft.TextField(
            label="Cedula",
            label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
            width=220,
            color=C_TEXT_PRIMARY,
            border_color=C_BG_ACCENT,
            bgcolor=C_BG_PANEL,
            on_change=mostrar_cliente,
            read_only=False,
        )

        nombre = ft.TextField(
            label="Nombre",
            label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
            width=220,
            color=C_TEXT_PRIMARY,
            border_color=C_BG_ACCENT,
            bgcolor=C_BG_PANEL,
            read_only=True,
        )

        celular = ft.TextField(
            label="Celular",
            label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
            width=220,
            color=C_TEXT_PRIMARY,
            border_color=C_BG_ACCENT,
            bgcolor=C_BG_PANEL,
            read_only=True,
        )

        img_cliente = ft.Image(
            src="assets/default.png",
            width=200,
            height=220,
            fit=ft.BoxFit.COVER,
        )
        maleta = ft.Checkbox(
            label="Maleta",
            disabled=True,
            label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
        )
        formulario_cliente = ft.Column(
            [
                ft.Text("Cliente", size=18, weight="bold", color=C_TEXT_PRIMARY),
                cedula,
                nombre,
                celular,
                maleta,
            ],
            spacing=10,
        )

        foto_cliente = ft.Container(
            content=img_cliente,
            width=220,
            height=240,
            bgcolor=C_BG_ACCENT,
            border_radius=8,
            border=ft.border.all(1, C_BORDER),
            alignment=ft.Alignment.CENTER,
        )

        panel_derecho = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [formulario_cliente, foto_cliente],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.ElevatedButton("Reservar", on_click=reservar),
                            ft.ElevatedButton("Limpiar", on_click=limpiar),
                        ],
                        alignment=ft.MainAxisAlignment.END,
                    ),
                ],
                spacing=16,
            ),
            width=560,
            height=MAIN_PANEL_HEIGHT,
            padding=15,
            border_radius=10,
            bgcolor=C_BG_PANEL,
            border=ft.border.all(1, C_BORDER),
        )

        contenido.controls.append(ft.Row([area_izquierda, panel_derecho], expand=True))

        page.update()

    inicio()


ft.app(target=main)
