"""
Простое Kivy приложение - Счётчик кликов
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window


class CounterApp(App):
    """Главный класс приложения"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.counter = 0
        
    def build(self):
        """Построение интерфейса приложения"""
        # Настройка окна
        Window.size = (400, 300)
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        
        # Создание главного контейнера
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Заголовок
        title = Label(
            text='Счётчик Кликов',
            font_size='32sp',
            size_hint=(1, 0.3),
            color=(0.2, 0.2, 0.8, 1),
            bold=True
        )
        
        # Счётчик
        self.counter_label = Label(
            text='0',
            font_size='64sp',
            size_hint=(1, 0.4),
            color=(0.1, 0.1, 0.1, 1),
            bold=True
        )
        
        # Контейнер для кнопок
        button_layout = BoxLayout(orientation='horizontal', spacing=10, size_hint=(1, 0.3))
        
        # Кнопка увеличения
        increment_btn = Button(
            text='+1',
            font_size='24sp',
            background_color=(0.3, 0.8, 0.3, 1),
            bold=True
        )
        increment_btn.bind(on_press=self.increment_counter)
        
        # Кнопка сброса
        reset_btn = Button(
            text='Сброс',
            font_size='24sp',
            background_color=(0.8, 0.3, 0.3, 1),
            bold=True
        )
        reset_btn.bind(on_press=self.reset_counter)
        
        # Добавление элементов
        button_layout.add_widget(increment_btn)
        button_layout.add_widget(reset_btn)
        
        layout.add_widget(title)
        layout.add_widget(self.counter_label)
        layout.add_widget(button_layout)
        
        return layout
    
    def increment_counter(self, instance):
        """Увеличение счётчика"""
        self.counter += 1
        self.counter_label.text = str(self.counter)
        
    def reset_counter(self, instance):
        """Сброс счётчика"""
        self.counter = 0
        self.counter_label.text = '0'


if __name__ == '__main__':
    CounterApp().run()
