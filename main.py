from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class JooNetwork(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=15
        )

        layout.add_widget(Label(
            text="JOO NETWORK",
            font_size=30
        ))

        layout.add_widget(Label(
            text="Welcome to your network center",
            font_size=16
        ))

        layout.add_widget(Button(
            text="Network Settings",
            font_size=20
        ))

        layout.add_widget(Button(
            text="Internet Information",
            font_size=20
        ))

        layout.add_widget(Button(
            text="About JOO NETWORK",
            font_size=20
        ))

        return layout

JooNetwork().run()
