import flet as ft

def navbar(on_home, mostrar_agregar):
    return ft.Container(
        padding=15,
        bgcolor=ft.Colors.BLUE_GREY_800,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.TextButton(
                    "Inicio",
                    icon=ft.Icons.HOME,
                    on_click=lambda e: on_home(),
                ),
                ft.TextButton(
                    "Agregar Película",
                    icon=ft.Icons.ADD,
                    on_click=lambda e: mostrar_agregar(),
                ),
            ],
        ),
    )
