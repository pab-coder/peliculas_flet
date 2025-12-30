import flet as ft
import asyncio
from services.pelicula_service import crear


def form_view(page, on_cancel, on_success):

    titulo = ft.TextField(label="Título")
    genero = ft.TextField(label="Género")
    calificacion = ft.TextField(
        label="Calificación (1-10)",
        keyboard_type=ft.KeyboardType.NUMBER
    )

    def mostrar_error(mensaje):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(mensaje),
            bgcolor=ft.Colors.RED
        )
        page.snack_bar.open = True
        page.update()

    def mostrar_exito(mensaje):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(mensaje),
            bgcolor=ft.Colors.GREEN
        )
        page.snack_bar.open = True
        page.update()

    def guardar_pelicula(e):
        # 1️⃣ Validar campos obligatorios
        if not titulo.value or not genero.value or not calificacion.value:
            mostrar_error("Todos los campos son obligatorios")
            return

        # 2️⃣ Validar número
        try:
            cal = int(calificacion.value)
        except ValueError:
            mostrar_error("La calificación debe ser un número")
            return

        # 3️⃣ Validar rango
        if cal < 1 or cal > 10:
            mostrar_error("La calificación debe estar entre 1 y 10")
            return

        # 4️⃣ Guardar
        datos = {
            "titulo": titulo.value.strip(),
            "genero": genero.value.strip(),
            "calificacion": cal,
        }

        try:
            crear(datos)
            on_success()
        except Exception:
            page.snack_bar = ft.SnackBar(
                content=ft.Text("❌ Error al guardar"),
                bgcolor=ft.Colors.RED
            )
            page.snack_bar.open = True
            page.update()

    return ft.Container(
        expand=True,
        content=ft.Column(
            width=350,
            spacing=15,
            controls=[
                ft.Text(
                    "Agregar Película",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                ),
                titulo,
                genero,
                calificacion,
                ft.Row(
                    controls=[
                        ft.ElevatedButton(
                            "Guardar",
                            icon=ft.Icons.SAVE,
                            on_click=guardar_pelicula
                        ),
                        ft.OutlinedButton(
                            "Cancelar",
                            on_click=on_cancel
                        )
                    ]
                )
            ]
        )
    )
