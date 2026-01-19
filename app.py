import flet as ft 
from sqlalchemy import create_engine # type: ignore
from dotenv import load_dotenv
from models import pelicula
from views.home_view import home_view
from views.form_view import form_view
from components.navbar import navbar  # [NUEVO]
import os



# ========================
# CONFIGURACIÓN DB
# ========================
load_dotenv()

DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)

VISTA_HOME = "home"
VISTA_FORM = "form"


def main(page: ft.Page):
    # 🔧 Configuración general de la página
    vista_actual = VISTA_HOME
    page.title = "🎞️ Flet Películas"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900
    pelicula_id_editar = None  # [NUEVO]
  
  
    content = ft.Container(
        expand=True,
        bgcolor=ft.Colors.BLACK,
    )
    
    def manejar_resultado(tipo, mensaje):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(mensaje),
            bgcolor=ft.Colors.GREEN if tipo == "success" else ft.Colors.RED
        )
        page.snack_bar.open = True

        if tipo == "success":
            mostrar_inicio()

        page.update()
    
    def guardar_pelicula(e):
        print("GUARDAR PELÍCULA")
        
    def render():
        if vista_actual == VISTA_HOME:
            content.content = home_view(page, on_edit=mostrar_editar, on_refresh=mostrar_inicio) # [MODIFICADO])
        elif vista_actual == VISTA_FORM:
            content.content = form_view(
                page,
                pelicula_id=pelicula_id_editar,  # [NUEVO]
                on_cancel=mostrar_inicio,
                on_success=manejar_resultado
            )
        page.update() 
        
    def mostrar_inicio(e=None):
        nonlocal vista_actual
        vista_actual = VISTA_HOME
        render()


    def mostrar_agregar(e=None):
        nonlocal vista_actual, pelicula_id_editar
        pelicula_id_editar = None # 🔥 LIMPIAR ESTADO
        print("🔥 CAMBIANDO A FORM 🔥")
        vista_actual = VISTA_FORM
        render()   
        
    def mostrar_editar(pelicula_id):  # [NUEVO]
        nonlocal vista_actual, pelicula_id_editar
        pelicula_id_editar = pelicula_id
        vista_actual = VISTA_FORM
        render()     

    # def mostrar_inicio(e=None, mensaje=None, tipo="success"):  # [NUEVO]
    #     content.content = home_view()

    #     if mensaje:
    #         color = ft.Colors.GREEN if tipo == "success" else ft.Colors.RED
    #         page.snack_bar = ft.SnackBar(
    #             ft.Text(mensaje),
    #             bgcolor=ft.Colors.GREEN
    #         )
    #         page.snack_bar.open = True
            
    #     page.update()
        
    # def mostrar_agregar(e=None):
    #      content.content = form_view(
    #     page,
    #     on_cancel=mostrar_inicio,
    #     on_success=manejar_resultado
    # )
    # page.update()
              
    
    # --------- LAYOUT BASE (🔴 AQUÍ ESTABA EL ERROR) ---------
    layout = ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            navbar(mostrar_inicio, mostrar_agregar),  # [NUEVO]
            content,    
        ],
    )
    

    page.add(layout) 
    render()
    #mostrar_inicio()  
ft.app(target=main)

