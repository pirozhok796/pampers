"""
Приложение Счётчик - CustomTkinter версия
Рабочая альтернатива Kivy приложению для Python 3.14
"""

import customtkinter as ctk


class CounterApp:
    """Приложение счётчика с современным дизайном"""
    
    def __init__(self):
        self.counter = 0
        
        # Настройка темы
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Создание главного окна
        self.app = ctk.CTk()
        self.app.title("Счётчик Кликов")
        self.app.geometry("400x350")
        
        self.setup_ui()
        
    def setup_ui(self):
        """Создание интерфейса"""
        
        # Заголовок
        title = ctk.CTkLabel(
            self.app,
            text="Счётчик Кликов",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=20)
        
        # Счётчик
        self.counter_label = ctk.CTkLabel(
            self.app,
            text="0",
            font=ctk.CTkFont(size=64, weight="bold"),
            text_color="#4CAF50"
        )
        self.counter_label.pack(pady=30)
        
        # Фрейм для кнопок
        button_frame = ctk.CTkFrame(self.app, fg_color="transparent")
        button_frame.pack(pady=20)
        
        # Кнопка увеличения
        increment_btn = ctk.CTkButton(
            button_frame,
            text="+1",
            font=ctk.CTkFont(size=24, weight="bold"),
            width=150,
            height=60,
            fg_color="#4CAF50",
            hover_color="#45a049",
            command=self.increment_counter
        )
        increment_btn.grid(row=0, column=0, padx=10)
        
        # Кнопка сброса
        reset_btn = ctk.CTkButton(
            button_frame,
            text="Сброс",
            font=ctk.CTkFont(size=24, weight="bold"),
            width=150,
            height=60,
            fg_color="#f44336",
            hover_color="#da190b",
            command=self.reset_counter
        )
        reset_btn.grid(row=0, column=1, padx=10)
        
        # Переключатель темы
        theme_switch = ctk.CTkSwitch(
            self.app,
            text="Светлая тема",
            command=self.toggle_theme
        )
        theme_switch.pack(pady=20)
        
    def increment_counter(self):
        """Увеличение счётчика"""
        self.counter += 1
        self.counter_label.configure(text=str(self.counter))
        
    def reset_counter(self):
        """Сброс счётчика"""
        self.counter = 0
        self.counter_label.configure(text="0")
        
    def toggle_theme(self):
        """Переключение темы"""
        current_mode = ctk.get_appearance_mode()
        new_mode = "light" if current_mode == "Dark" else "dark"
        ctk.set_appearance_mode(new_mode)
        
    def run(self):
        """Запуск приложения"""
        self.app.mainloop()


if __name__ == '__main__':
    app = CounterApp()
    app.run()
