import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner

class FilmeApp(App):
    def build(self):
        # Layout principal
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Entrada do nome
        self.nome_input = TextInput(hint_text="Digite seu nome", multiline=False)
        self.layout.add_widget(self.nome_input)

        # Seleção de gênero com Spinner
        self.genero_spinner = Spinner(
            text="Escolha um gênero",
            values=("Ação", "Comédia", "Animação"),
            size_hint=(1, 0.3)
        )
        self.layout.add_widget(self.genero_spinner)

        # Botão de sugestão
        self.botao_sugerir = Button(text="Sugerir Filme", size_hint=(1, 0.3))
        self.botao_sugerir.bind(on_press=self.sugerir_filme)
        self.layout.add_widget(self.botao_sugerir)

        # Botão de limpar
        self.botao_limpar = Button(text="Limpar", size_hint=(1, 0.3))
        self.botao_limpar.bind(on_press=self.limpar)
        self.layout.add_widget(self.botao_limpar)

        # Label de saída
        self.resultado = Label(text="", halign="center", valign="middle")
        self.layout.add_widget(self.resultado)

        return self.layout

    def sugerir_filme(self, instance):
        nome = self.nome_input.text.strip()
        genero = self.genero_spinner.text

        # Listas de filmes por gênero (com ano de lançamento)
        filmes_acao = [
            ("Matrix", 1999),
            ("Mad Max: Estrada da Fúria", 2015),
            ("Gladiador", 2000),
            ("John Wick", 2014)
        ]
        filmes_comedia = [
            ("As Branquelas", 2004),
            ("Se Beber, Não Case!", 2009),
            ("O Máskara", 1994),
            ("Superbad", 2007)
        ]
        filmes_animacao = [
            ("Toy Story", 1995),
            ("Shrek", 2001),
            ("Procurando Nemo", 2003),
            ("Divertida Mente", 2015)
        ]

        if not nome:
            self.resultado.text = " Digite seu nome antes de continuar."
            return

        if genero == "Escolha um gênero":
            self.resultado.text = " Selecione um gênero de filme."
            return

        if genero == "Ação":
            filme, ano = random.choice(filmes_acao)
        elif genero == "Comédia":
            filme, ano = random.choice(filmes_comedia)
        elif genero == "Animação":
            filme, ano = random.choice(filmes_animacao)
        else:
            self.resultado.text = " Gênero inválido."
            return

        self.resultado.text = f"Olá, {nome}! Sua sugestão de filme de {genero} é: {filme} ({ano})."

    def limpar(self, instance):
        self.nome_input.text = ""
        self.genero_spinner.text = "Escolha um gênero"
        self.resultado.text = ""

if __name__ == "__main__":
    FilmeApp().run()
