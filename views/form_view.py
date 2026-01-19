import flet as ft
from services.pelicula_service import crear, obtener_por_id, actualizar


def form_view(page, on_cancel, on_success, pelicula_id=None):

    titulo = ft.TextField(label="Título")
    genero = ft.TextField(label="Género")
    calificacion = ft.TextField(
        label="Calificación (1-10)",
        keyboard_type=ft.KeyboardType.NUMBER
    )

    # =========================
    # CARGAR DATOS (EDITAR)
    # =========================
    if pelicula_id:
        pelicula = obtener_por_id(pelicula_id)

        if pelicula:
            titulo.value = pelicula.titulo
            genero.value = pelicula.genero
            calificacion.value = str(pelicula.calificacion)

    texto_boton = "Guardar cambios" if pelicula_id else "Guardar"

    # =========================
    # GUARDAR / ACTUALIZAR
    # =========================
    def guardar_pelicula(e):
        if not titulo.value or not genero.value or not calificacion.value:
            on_success("error", "Todos los campos son obligatorios")
            return

        try:
            cal = int(calificacion.value)
        except ValueError:
            on_success("error", "La calificación debe ser un número")
            return

        if cal < 1 or cal > 10:
            on_success("error", "La calificación debe estar entre 1 y 10")
            return

        datos = {
            "titulo": titulo.value.strip(),
            "genero": genero.value.strip(),
            "calificacion": cal,
        }

        try:
            if pelicula_id:
                actualizar(pelicula_id, datos)
                on_success("success", "✏️ Película actualizada")
            else:
                crear(datos)
                on_success("success", "🎉 Película guardada")

        except Exception as e:
            print(e)
            on_success("error", "❌ Error al guardar")

    # =========================
    # UI
    # =========================
    return ft.Container(
        expand=True,
        content=ft.Column(
            width=350,
            spacing=15,
            controls=[
                ft.Text(
                    "Editar Película" if pelicula_id else "Agregar Película",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                ),
                titulo,
                genero,
                calificacion,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.ElevatedButton(
                            texto_boton,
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
