import flet as ft

def main(page: ft.Page):
    # Configuración de la ventana
    page.title = "Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600
    
    # 1. Estilo para el texto "Arriba" (Basado en el original)
    estilo_texto1 = ft.TextStyle(
        bgcolor="#f6e7af", # color de fondo
        color="#e2856b",   # color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )

    # 2. Estilo para el texto "Medio"
    estilo_texto2 = ft.TextStyle(
        bgcolor="#d0f0c0", # Verde pastel
        color="#2e8b57",   # Verde mar
        weight=ft.FontWeight.W_500,
        font_family="Courier New", 
        size=36,
        italic=True
    )

    # 3. Estilo para el texto "Abajo"
    estilo_texto3 = ft.TextStyle(
        bgcolor="#b0e0e6", # Azul claro
        color="#000080",   # Azul marino
        weight=ft.FontWeight.NORMAL,
        font_family="Verdana",
        size=24,
        decoration=ft.TextDecoration.UNDERLINE
    )

    # Se crean los componentes aplicando los estilos correspondientes
    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio", style=estilo_texto2)
    texto3 = ft.Text("Abajo", style=estilo_texto3)

    # Se agregan los textos a la página
    page.add(texto1, texto2, texto3)

# Línea necesaria para ejecutar la aplicación
ft.app(target=main)