import flet as ft


async def main(page: ft.Page):
    page.title = "ShamCash"
    page.theme_mode = ft.ThemeMode.DARK
    page.rtl = True
    page.bgcolor = "#0F1220"
    page.padding = 0

    page.add(ft.Container(expand=True, alignment=ft.Alignment.CENTER, content=ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.Text("ShamCash", size=32, weight=ft.FontWeight.BOLD), ft.Text("هذا نسخة المصدر البدئية — افتح index.html للواجهة الكاملة." , text_align=ft.TextAlign.CENTER)])))


ft.run(main)
