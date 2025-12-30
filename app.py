import flet as ft 
from sqlalchemy import create_engine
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

def main(page: ft.Page):
    # 🔧 Configuración general de la página
    page.title = "🎞️ Flet Películas"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900
  
    content = ft.Container(
        expand=True,
        bgcolor=ft.Colors.BLACK,
    )
    
    def guardar_pelicula(e):
        print("GUARDAR PELÍCULA") 

    def mostrar_inicio(e=None, mensaje=None):  # [NUEVO]
        content.content = home_view()

        if mensaje:
            page.snack_bar = ft.SnackBar(
                ft.Text(mensaje),
                bgcolor=ft.Colors.GREEN
            )
            page.snack_bar.open = True
            
    page.update()
        
    def mostrar_agregar(e=None):
        content.content = form_view(
        page,
        on_cancel=mostrar_inicio,
        on_success=lambda: mostrar_inicio("🎉 Película guardada con éxito")  
        )
        page.update()          
    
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
    mostrar_inicio()  
ft.app(target=main)

