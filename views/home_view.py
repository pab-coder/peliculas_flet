import flet as ft
from services.pelicula_service import obtener_todos, eliminar


def home_view(page: ft.Page, on_edit, on_refresh):

    peliculas = obtener_todos()
    pelicula_id = {"value": None}

    def abrir_dialogo(pid):
        pelicula_id["value"] = pid
        dialog.open = True
        page.update()

    def cerrar_dialogo(e=None):
        dialog.open = False
        page.update()

    def confirmar_eliminar(e):
        eliminar(pelicula_id["value"])
        dialog.open = False

        page.snack_bar = ft.SnackBar(
            content=ft.Text("🗑️ Película eliminada"),
            bgcolor=ft.Colors.GREEN
        )
        page.snack_bar.open = True

        page.update()
        on_refresh()  # 🔥 refresca la vista HOME

    dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Confirmar eliminación"),
        content=ft.Text("¿Seguro que deseas eliminar esta película?"),
        actions=[
            ft.TextButton("Cancelar", on_click=cerrar_dialogo),
            ft.ElevatedButton(
                "Eliminar",
                bgcolor=ft.Colors.RED,
                color=ft.Colors.WHITE,
                on_click=confirmar_eliminar
            ),
        ],
    )

    # 🔥🔥🔥 ESTA ES LA LÍNEA QUE TE FALTABA
    if dialog not in page.overlay:
        page.overlay.append(dialog)

    filas = []
    for p in peliculas:
        filas.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(p.id))),
                    ft.DataCell(ft.Text(p.titulo)),
                    ft.DataCell(ft.Text(p.genero)),
                    ft.DataCell(ft.Text(str(p.calificacion))),
                    ft.DataCell(
                        ft.IconButton(
                            icon=ft.Icons.EDIT,
                            icon_color=ft.Colors.AMBER,
                            on_click=lambda e, pid=p.id: on_edit(pid)
                        )
                    ),
                    ft.DataCell(
                        ft.IconButton(
                            icon=ft.Icons.DELETE,
                            icon_color=ft.Colors.RED,
                            on_click=lambda e, pid=p.id: abrir_dialogo(pid)
                        )
                    ),
                ]
            )
        )

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Título")),
            ft.DataColumn(ft.Text("Género")),
            ft.DataColumn(ft.Text("Calificación")),
            ft.DataColumn(ft.Text("Editar")),
            ft.DataColumn(ft.Text("Eliminar")),
        ],
        rows=filas,
    )

    return ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            expand=True,
            spacing=15,
            controls=[ 
                # 🔹 HEADER (FIJO)
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.MOVIE, size=40, color=ft.Colors.AMBER),
                        ft.Text(
                            "Listado de Películas",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE,
                        ),
                    ],
                ),
                    # 🔹 TABLA CON SCROLL
                ft.Container(
                    expand=True,
                    content=ft.ListView(
                        expand=True,
                        controls=[tabla],
                    ),
                ),
            ],
        ),
    )

