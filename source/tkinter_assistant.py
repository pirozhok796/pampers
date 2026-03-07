"""
Персональный Помощник - CustomTkinter версия
Продвинутое приложение с различными функциями
"""

import customtkinter as ctk
from datetime import datetime
import time


class PersonalAssistantApp:
    """Приложение персональный помощник"""
    
    def __init__(self):
        self.notes = []
        self.timer_running = False
        self.timer_value = 0
        self.timer_job = None
        
        # Настройка темы
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Создание главного окна
        self.app = ctk.CTk()
        self.app.title("Персональный Помощник")
        self.app.geometry("600x700")
        
        self.setup_ui()
        
    def setup_ui(self):
        """Создание интерфейса"""
        
        # Заголовок
        header = ctk.CTkLabel(
            self.app,
            text="Персональный Помощник",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        header.pack(pady=10)
        
        # Создание вкладок
        tabview = ctk.CTkTabview(self.app, width=580, height=620)
        tabview.pack(pady=10, padx=10)
        
        # Вкладка заметок
        tab_notes = tabview.add("📝 Заметки")
        self.setup_notes_tab(tab_notes)
        
        # Вкладка таймера
        tab_timer = tabview.add("⏱️ Таймер")
        self.setup_timer_tab(tab_timer)
        
        # Вкладка настроек
        tab_settings = tabview.add("⚙️ Настройки")
        self.setup_settings_tab(tab_settings)
        
    def setup_notes_tab(self, tab):
        """Настройка вкладки заметок"""
        
        # Поле ввода
        self.note_input = ctk.CTkEntry(
            tab,
            placeholder_text="Введите заметку...",
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.note_input.pack(pady=10, padx=20, fill="x")
        
        # Кнопка добавления
        add_btn = ctk.CTkButton(
            tab,
            text="Добавить заметку",
            height=40,
            font=ctk.CTkFont(size=16),
            fg_color="#4CAF50",
            hover_color="#45a049",
            command=self.add_note
        )
        add_btn.pack(pady=5, padx=20, fill="x")
        
        # Область для заметок
        notes_label = ctk.CTkLabel(
            tab,
            text="Ваши заметки:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        notes_label.pack(pady=(10, 5))
        
        # Scrollable фрейм для заметок
        self.notes_frame = ctk.CTkScrollableFrame(
            tab,
            width=520,
            height=350
        )
        self.notes_frame.pack(pady=5, padx=20, fill="both", expand=True)
        
    def setup_timer_tab(self, tab):
        """Настройка вкладки таймера"""
        
        # Отображение времени
        self.timer_label = ctk.CTkLabel(
            tab,
            text="00:00",
            font=ctk.CTkFont(size=72, weight="bold"),
            text_color="#FFD700"
        )
        self.timer_label.pack(pady=40)
        
        # Прогресс-бар
        self.progress_bar = ctk.CTkProgressBar(
            tab,
            width=500,
            height=20
        )
        self.progress_bar.pack(pady=20)
        self.progress_bar.set(0)
        
        # Фрейм для кнопок
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=30)
        
        # Кнопка старт/стоп
        self.start_btn = ctk.CTkButton(
            button_frame,
            text="Старт",
            width=200,
            height=60,
            font=ctk.CTkFont(size=20, weight="bold"),
            fg_color="#4CAF50",
            hover_color="#45a049",
            command=self.toggle_timer
        )
        self.start_btn.grid(row=0, column=0, padx=10)
        
        # Кнопка сброса
        reset_btn = ctk.CTkButton(
            button_frame,
            text="Сброс",
            width=200,
            height=60,
            font=ctk.CTkFont(size=20, weight="bold"),
            fg_color="#f44336",
            hover_color="#da190b",
            command=self.reset_timer
        )
        reset_btn.grid(row=0, column=1, padx=10)
        
        # Статистика
        self.stats_label = ctk.CTkLabel(
            tab,
            text="Сессий завершено: 0",
            font=ctk.CTkFont(size=14)
        )
        self.stats_label.pack(pady=20)
        self.sessions_completed = 0
        
    def setup_settings_tab(self, tab):
        """Настройка вкладки настроек"""
        
        # Секция темы
        theme_frame = ctk.CTkFrame(tab)
        theme_frame.pack(pady=20, padx=20, fill="x")
        
        theme_label = ctk.CTkLabel(
            theme_frame,
            text="Тема оформления:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        theme_label.pack(pady=10)
        
        # Переключатель темы
        self.theme_switch = ctk.CTkSwitch(
            theme_frame,
            text="Светлая тема",
            font=ctk.CTkFont(size=14),
            command=self.toggle_theme
        )
        self.theme_switch.pack(pady=10)
        
        # Секция цветовой схемы
        color_frame = ctk.CTkFrame(tab)
        color_frame.pack(pady=20, padx=20, fill="x")
        
        color_label = ctk.CTkLabel(
            color_frame,
            text="Цветовая схема:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        color_label.pack(pady=10)
        
        # Выбор цветовой схемы
        self.color_menu = ctk.CTkOptionMenu(
            color_frame,
            values=["blue", "green", "dark-blue"],
            command=self.change_color_theme,
            font=ctk.CTkFont(size=14)
        )
        self.color_menu.pack(pady=10)
        
        # Информация о приложении
        info_frame = ctk.CTkFrame(tab)
        info_frame.pack(pady=20, padx=20, fill="x")
        
        info_text = ctk.CTkLabel(
            info_frame,
            text="Персональный Помощник v1.0\n\n"
                 "Создано с использованием CustomTkinter\n"
                 "Совместимо с Python 3.14",
            font=ctk.CTkFont(size=12),
            justify="center"
        )
        info_text.pack(pady=20)
        
    def add_note(self):
        """Добавление заметки"""
        note_text = self.note_input.get().strip()
        if note_text:
            timestamp = datetime.now().strftime("%H:%M:%S")
            
            # Создание фрейма для заметки
            note_frame = ctk.CTkFrame(self.notes_frame)
            note_frame.pack(pady=5, padx=5, fill="x")
            
            # Текст заметки
            note_label = ctk.CTkLabel(
                note_frame,
                text=f"[{timestamp}] {note_text}",
                font=ctk.CTkFont(size=12),
                anchor="w"
            )
            note_label.pack(side="left", padx=10, pady=5, fill="x", expand=True)
            
            # Кнопка удаления
            delete_btn = ctk.CTkButton(
                note_frame,
                text="❌",
                width=30,
                height=30,
                fg_color="#f44336",
                hover_color="#da190b",
                command=lambda: note_frame.destroy()
            )
            delete_btn.pack(side="right", padx=5, pady=5)
            
            self.notes.append(note_text)
            self.note_input.delete(0, "end")
            
    def toggle_timer(self):
        """Запуск/остановка таймера"""
        if not self.timer_running:
            self.timer_running = True
            self.start_btn.configure(
                text="Стоп",
                fg_color="#FF9800",
                hover_color="#F57C00"
            )
            self.update_timer()
        else:
            self.timer_running = False
            self.start_btn.configure(
                text="Старт",
                fg_color="#4CAF50",
                hover_color="#45a049"
            )
            if self.timer_job:
                self.app.after_cancel(self.timer_job)
                
    def update_timer(self):
        """Обновление таймера"""
        if self.timer_running:
            self.timer_value += 1
            minutes = self.timer_value // 60
            seconds = self.timer_value % 60
            self.timer_label.configure(text=f"{minutes:02d}:{seconds:02d}")
            
            # Обновление прогресс-бара (циклично каждую минуту)
            progress = (seconds / 60)
            self.progress_bar.set(progress)
            
            # Запланировать следующее обновление
            self.timer_job = self.app.after(1000, self.update_timer)
            
    def reset_timer(self):
        """Сброс таймера"""
        if self.timer_running:
            self.sessions_completed += 1
            self.stats_label.configure(
                text=f"Сессий завершено: {self.sessions_completed}"
            )
        
        self.timer_value = 0
        self.timer_label.configure(text="00:00")
        self.progress_bar.set(0)
        
        if self.timer_running:
            self.toggle_timer()
            
    def toggle_theme(self):
        """Переключение темы"""
        current_mode = ctk.get_appearance_mode()
        new_mode = "light" if current_mode == "Dark" else "dark"
        ctk.set_appearance_mode(new_mode)
        
    def change_color_theme(self, choice):
        """Изменение цветовой схемы"""
        ctk.set_default_color_theme(choice)
        
    def run(self):
        """Запуск приложения"""
        self.app.mainloop()


if __name__ == '__main__':
    app = PersonalAssistantApp()
    app.run()
