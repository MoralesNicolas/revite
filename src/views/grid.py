import flet as ft

def grid(page: ft.Page):
    page.add(
        ft.GridView(
            expand=True,
            runs_count=2,
            spacing=10,
            run_spacing=10,
            controls=[
                ft.Container(
                    content=ft.Text(f"Item {i}"),
                    alignment=ft.Alignment.CENTER,
                    bgcolor=ft.Colors.BLUE_400,
                    border_radius=10,
                    height=100
                )
                for i in range(10)
            ]
        )
    )

ft.app(target=grid)