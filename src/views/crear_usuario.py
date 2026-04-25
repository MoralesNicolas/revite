import flet as ft
import json
import os


def crear_usuario_ui(page: ft.Page, on_cancelar=None):
    name = ft.TextField(
        label="Nombre",
        prefix_icon=ft.Icons.PERSON,
        border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
    )
    cedula = ft.TextField(
        label="Cedula",
        prefix_icon=ft.Icons.BADGE,
        border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
    )
    celular = ft.TextField(
        label="Celular",
        prefix_icon=ft.Icons.PHONE,
        border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.WHITE_60),
    )

    foto_cliente = ft.Image(
        src="assets/default.png",
        width=120,
        height=120,
        fit=ft.BoxFit.COVER,
    )
    texto_estado = ft.Text(
        "Rellena el formulario",
        size=12,
        color=ft.Colors.BLUE_GREY_400,
    )
    maleta = ft.Checkbox(label="Tiene maleta")

    async def seleccionar_archivos(e):
        picker = ft.FilePicker()
        file = await picker.pick_files(allow_multiple=False)
        if file:
            foto_cliente.src = file[0].path
            page.update()

    def guardar(e):
        if not name.value or not cedula.value or not celular.value:
            texto_estado.value = "Debes rellenar todos los campos"
            texto_estado.color = ft.Colors.RED
        else:
            nuevo_cliente = {
                "nombre": name.value,
                "cedula": cedula.value,
                "celular": celular.value,
                "foto": foto_cliente.src,
                "maleta": bool(maleta.value),
            }
            archivo = "src/data/clientes.json"
            try:
                clientes = []
                if os.path.exists(archivo):
                    with open(archivo, "r", encoding="utf-8") as f:
                        try:
                            clientes = json.load(f)
                        except (json.JSONDecodeError, ValueError):
                            clientes = []
                clientes.append(nuevo_cliente)
                with open(archivo, "w", encoding="utf-8") as f:
                    json.dump(clientes, f, ensure_ascii=False, indent=2)
                texto_estado.value = "Cliente guardado con exito"
                texto_estado.color = ft.Colors.GREEN
                name.value = ""
                cedula.value = ""
                celular.value = ""
                maleta.value = False
                foto_cliente.src = "assets/default.png"
            except Exception as ex:
                texto_estado.value = f"Error al guardar: {str(ex)}"
                texto_estado.color = ft.Colors.RED
        page.update()

    cliente = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "Crear Cliente",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Divider(height=10, color="transparent"),
                ft.Container(foto_cliente, alignment=ft.Alignment.CENTER),
                name,
                cedula,
                celular,
                maleta,
                ft.Container(height=10),
                ft.ElevatedButton(
                    "Subir foto",
                    icon=ft.Icons.UPLOAD_FILE,
                    width=200,
                    on_click=seleccionar_archivos,
                ),
                ft.Container(height=10),
                ft.Row(
                    [
                        ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, on_click=guardar),
                        ft.OutlinedButton("Cancelar", icon=ft.Icons.CLOSE, on_click=on_cancelar),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                ),
                ft.Container(height=10),
                texto_estado,
            ],
            spacing=10,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=370,
        padding=20,
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=15,
        shadow=ft.BoxShadow(blur_radius=15, spread_radius=1, color=ft.Colors.BLACK54),
    )
    page.update()
    return cliente
