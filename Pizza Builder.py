import flet as ft

def main(page: ft.Page):

    olive = ft.Image(top=50, left=50, height=300, width=500, src="olive.png", visible=False)
    mushroom = ft.Image(top=50, left=50,height=300, width=500, src="mushroom.png", visible=False)
    peperoni = ft.Image(top=50, left=50,height=300, width=500, src="peperoni.png", visible=False)
    plain_pizza = ft.Image(height=400, width=600, src="plain pizza.png")

    page.theme_mode = "LIGHT"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def toggle(e):
        peperoni.visible = peperoniON.value
        mushroom.visible = mushroomON.value
        olive.visible = oliveON.value
        page.update()

    peperoniON = ft.Switch(label="Add Peperoni", on_change=toggle)
    mushroomON = ft.Switch(label="Add Mushroom", on_change=toggle)
    oliveON = ft.Switch(label="Add Bacon", on_change=toggle)
    
    page.add(
        ft.Stack([
            plain_pizza,
            peperoni,
            mushroom,
            olive,
        ]),
        ft.Row([peperoniON, mushroomON, oliveON], alignment=ft.MainAxisAlignment.CENTER)
    )

ft.run(main=main, assets_dir="pizza_assets")