from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

class VIPAIApp(App):

    def build(self):
        Window.clearcolor = (0.04, 0.07, 0.13, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        title = Label(
            text="[b]VIPAI[/b]",
            markup=True,
            font_size=36
        )
        layout.add_widget(title)

        subtitle = Label(
            text="Virtual Manager Assistant\nVoice Command",
            font_size=18
        )
        layout.add_widget(subtitle)

        self.command = TextInput(
            hint_text="Enter your command...",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        layout.add_widget(self.command)

        btn = Button(
            text="ADD TASK",
            size_hint_y=None,
            height=55
        )
        btn.bind(on_press=self.add_task)
        layout.add_widget(btn)

        self.response = Label(
            text="Welcome to VIPAI!",
            font_size=18
        )
        layout.add_widget(self.response)

        return layout

    def add_task(self, instance):
        task = self.command.text.strip()

        if task:
            self.response.text = "Task saved:\n" + task
            self.command.text = ""
        else:
            self.response.text = "Please enter a task."

if __name__ == "__main__":
    VIPAIApp().run()
  
