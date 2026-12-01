import random
import string
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.clipboard import Clipboard

def gerar_codigo_xbox():
    blocos = [''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) for _ in range(5)]
    return '-'.join(blocos)

class GeradorApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        self.titulo = Label(
            text="Gerador de Códigos",
            font_size='24sp',
            size_hint=(1, 0.15)
        )
        
        self.resultado = Label(
            text="Clique no botão abaixo para gerar",
            font_size='16sp',
            halign='center',
            size_hint=(1, 0.65)
        )
        
        self.btn_gerar = Button(
            text="Gerar 10 Códigos",
            font_size='18sp',
            size_hint=(1, 0.1),
            background_color=(0.1, 0.6, 0.2, 1)
        )
        self.btn_gerar.bind(on_press=self.atualizar_codigos)

        self.btn_copiar = Button(
            text="Copiar Todos",
            font_size='16sp',
            size_hint=(1, 0.1)
        )
        self.btn_copiar.bind(on_press=self.copiar_codigos)
        
        self.layout.add_widget(self.titulo)
        self.layout.add_widget(self.resultado)
        self.layout.add_widget(self.btn_gerar)
        self.layout.add_widget(self.btn_copiar)
        
        return self.layout

    def atualizar_codigos(self, instance):
        codigos = [gerar_codigo_xbox() for _ in range(10)]
        self.resultado.text = "\n".join(codigos)

    def copiar_codigos(self, instance):
        if "Clique no botão" not in self.resultado.text:
            Clipboard.copy(self.resultado.text)
            self.btn_copiar.text = "Copiado!"

if __name__ == '__main__':
    GeradorApp().run()
