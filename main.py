from kivy.app import App
from kivy.uix.label import Label

class RemoteApp(App):
    def build(self):
        return Label(text="Hello APK from GitHub Actions")

RemoteApp().run()
