"""
Продвинутое Kivy приложение - Персональный помощник
Демонстрирует различные виджеты и возможности Kivy
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.slider import Slider
from kivy.uix.switch import Switch
from kivy.uix.progressbar import ProgressBar
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.clock import Clock
from datetime import datetime


class PersonalAssistantApp(App):
    """Приложение-помощник с различными инструментами"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.notes = []
        self.timer_running = False
        self.timer_value = 0
        
    def build(self):
        """Построение интерфейса"""
        Window.size = (600, 800)
        Window.clearcolor = (0.1, 0.1, 0.15, 1)
        
        # Главный контейнер
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Заголовок
        header = Label(
            text='Персональный Помощник',
            font_size='28sp',
            size_hint=(1, 0.08),
            color=(1, 1, 1, 1),
            bold=True
        )
        main_layout.add_widget(header)
        
        # Секция заметок
        notes_section = self.create_notes_section()
        main_layout.add_widget(notes_section)
        
        # Секция таймера
        timer_section = self.create_timer_section()
        main_layout.add_widget(timer_section)
        
        # Секция настроек
        settings_section = self.create_settings_section()
        main_layout.add_widget(settings_section)
        
        return main_layout
    
    def create_notes_section(self):
        """Создание секции заметок"""
        section = BoxLayout(orientation='vertical', size_hint=(1, 0.4), spacing=5)
        
        # Заголовок секции
        title = Label(
            text='📝 Заметки',
            font_size='20sp',
            size_hint=(1, 0.15),
            color=(0.5, 0.8, 1, 1),
            bold=True
        )
        section.add_widget(title)
        
        # Поле ввода заметки
        self.note_input = TextInput(
            hint_text='Введите заметку...',
            size_hint=(1, 0.25),
            multiline=False,
            font_size='16sp'
        )
        section.add_widget(self.note_input)
        
        # Кнопка добавления
        add_btn = Button(
            text='Добавить заметку',
            size_hint=(1, 0.15),
            background_color=(0.3, 0.7, 0.3, 1),
            font_size='16sp'
        )
        add_btn.bind(on_press=self.add_note)
        section.add_widget(add_btn)
        
        # Список заметок
        scroll = ScrollView(size_hint=(1, 0.45))
        self.notes_layout = BoxLayout(orientation='vertical', spacing=5, size_hint_y=None)
        self.notes_layout.bind(minimum_height=self.notes_layout.setter('height'))
        scroll.add_widget(self.notes_layout)
        section.add_widget(scroll)
        
        return section
    
    def create_timer_section(self):
        """Создание секции таймера"""
        section = BoxLayout(orientation='vertical', size_hint=(1, 0.3), spacing=5)
        
        # Заголовок секции
        title = Label(
            text='⏱️ Таймер',
            font_size='20sp',
            size_hint=(1, 0.2),
            color=(1, 0.8, 0.5, 1),
            bold=True
        )
        section.add_widget(title)
        
        # Отображение времени
        self.timer_label = Label(
            text='00:00',
            font_size='40sp',
            size_hint=(1, 0.3),
            color=(1, 1, 0, 1),
            bold=True
        )
        section.add_widget(self.timer_label)
        
        # Прогресс-бар
        self.progress_bar = ProgressBar(max=100, size_hint=(1, 0.1))
        section.add_widget(self.progress_bar)
        
        # Кнопки управления
        controls = BoxLayout(size_hint=(1, 0.4), spacing=10)
        
        self.start_btn = Button(
            text='Старт',
            background_color=(0.3, 0.8, 0.3, 1),
            font_size='16sp'
        )
        self.start_btn.bind(on_press=self.toggle_timer)
        controls.add_widget(self.start_btn)
        
        reset_btn = Button(
            text='Сброс',
            background_color=(0.8, 0.3, 0.3, 1),
            font_size='16sp'
        )
        reset_btn.bind(on_press=self.reset_timer)
        controls.add_widget(reset_btn)
        
        section.add_widget(controls)
        
        return section
    
    def create_settings_section(self):
        """Создание секции настроек"""
        section = BoxLayout(orientation='vertical', size_hint=(1, 0.22), spacing=5)
        
        # Заголовок секции
        title = Label(
            text='⚙️ Настройки',
            font_size='20sp',
            size_hint=(1, 0.25),
            color=(0.8, 0.5, 1, 1),
            bold=True
        )
        section.add_widget(title)
        
        # Настройка яркости
        brightness_layout = BoxLayout(size_hint=(1, 0.35), spacing=10)
        brightness_layout.add_widget(Label(text='Яркость:', font_size='16sp', size_hint=(0.3, 1)))
        self.brightness_slider = Slider(min=0, max=100, value=50, size_hint=(0.7, 1))
        self.brightness_slider.bind(value=self.on_brightness_change)
        brightness_layout.add_widget(self.brightness_slider)
        section.add_widget(brightness_layout)
        
        # Переключатель темной темы
        theme_layout = BoxLayout(size_hint=(1, 0.35), spacing=10)
        theme_layout.add_widget(Label(text='Темная тема:', font_size='16sp', size_hint=(0.6, 1)))
        self.theme_switch = Switch(size_hint=(0.4, 1))
        self.theme_switch.bind(active=self.on_theme_change)
        theme_layout.add_widget(self.theme_switch)
        section.add_widget(theme_layout)
        
        return section
    
    def add_note(self, instance):
        """Добавление заметки"""
        note_text = self.note_input.text.strip()
        if note_text:
            timestamp = datetime.now().strftime("%H:%M:%S")
            note_label = Label(
                text=f"[{timestamp}] {note_text}",
                size_hint_y=None,
                height=40,
                color=(1, 1, 1, 1),
                font_size='14sp'
            )
            self.notes_layout.add_widget(note_label)
            self.notes.append(note_text)
            self.note_input.text = ''
    
    def toggle_timer(self, instance):
        """Запуск/остановка таймера"""
        if not self.timer_running:
            self.timer_running = True
            self.start_btn.text = 'Стоп'
            self.start_btn.background_color = (0.8, 0.5, 0.3, 1)
            Clock.schedule_interval(self.update_timer, 1)
        else:
            self.timer_running = False
            self.start_btn.text = 'Старт'
            self.start_btn.background_color = (0.3, 0.8, 0.3, 1)
            Clock.unschedule(self.update_timer)
    
    def update_timer(self, dt):
        """Обновление таймера"""
        self.timer_value += 1
        minutes = self.timer_value // 60
        seconds = self.timer_value % 60
        self.timer_label.text = f"{minutes:02d}:{seconds:02d}"
        self.progress_bar.value = (self.timer_value % 60) * 100 / 60
    
    def reset_timer(self, instance):
        """Сброс таймера"""
        self.timer_value = 0
        self.timer_label.text = '00:00'
        self.progress_bar.value = 0
        if self.timer_running:
            self.toggle_timer(None)
    
    def on_brightness_change(self, instance, value):
        """Изменение яркости"""
        # Симуляция изменения яркости через прозрачность окна
        pass
    
    def on_theme_change(self, instance, value):
        """Изменение темы"""
        if value:
            Window.clearcolor = (0.05, 0.05, 0.08, 1)
        else:
            Window.clearcolor = (0.1, 0.1, 0.15, 1)


if __name__ == '__main__':
    PersonalAssistantApp().run()
