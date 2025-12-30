import flet as ft
from services.pelicula_service import obtener_todos


def home_view():
    peliculas = obtener_todos()
    print("PELÍCULAS:", peliculas)
    
    filas = []
    for p in peliculas:
        filas.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(p.id), color=ft.Colors.WHITE)),
                    ft.DataCell(ft.Text(p.titulo, color=ft.Colors.WHITE)),
                    ft.DataCell(ft.Text(p.genero, color=ft.Colors.WHITE)),
                    ft.DataCell(ft.Text(str(p.calificacion), color=ft.Colors.WHITE)),
                    ft.DataCell(ft.Text("-", color=ft.Colors.GREY_400)),
                ]
            )
        )

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("ID", color=ft.Colors.WHITE)),
            ft.DataColumn(ft.Text("Título", color=ft.Colors.WHITE)),
            ft.DataColumn(ft.Text("Género", color=ft.Colors.WHITE)),
            ft.DataColumn(ft.Text("Calificación", color=ft.Colors.WHITE)),
            ft.DataColumn(ft.Text("Acciones", color=ft.Colors.WHITE)),
        ],
        rows=filas,
    )

    return ft.Container(  # 🔴 ESTO ES CLAVE
        expand=True,
        padding=20,
        content=ft.Column(
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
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
                tabla,
            ],
        ),
    )
    
    
        # padding=20,
        # bgcolor=ft.Colors.BLACK,
        # expand=True,
    
    # contenido = ft.Column(
    #     expand=True,
    #     alignment=ft.MainAxisAlignment.CENTER,
    #     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    #     controls=[
    #         ft.Icon(
    #             ft.Icons.MOVIE,
    #             size=64,
    #             color=ft.Colors.AMBER_300
    #         ),
    #         ft.Text(
    #             "Listado de Películas",
    #             size=26,
    #             weight=ft.FontWeight.BOLD,
    #             color=ft.Colors.WHITE
    #         ),
    #         ft.Container(
    #             expand=True,
    #             padding=20,
    #             content=tabla
    #         ),
    #     ],
    # )
