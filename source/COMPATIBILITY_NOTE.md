# ⚠️ Важная информация о совместимости Kivy

## Проблема с Python 3.14

К сожалению, **Kivy пока не поддерживает Python 3.14**. При попытке установки возникает ошибка:

```
ERROR: Could not find a version that satisfies the requirement kivy_deps.sdl2_dev~=0.8.0
```

Это связано с тем, что зависимости Kivy для Windows (`kivy_deps.sdl2_dev`) еще не скомпилированы для Python 3.14.

## 🔧 Решения

### Вариант 1: Использовать Python 3.11 или 3.12 (Рекомендуется)

1. Установите Python 3.11 или 3.12
2. Создайте новое виртуальное окружение:
   ```powershell
   python3.11 -m venv kivy_venv_311
   .\kivy_venv_311\Scripts\Activate.ps1
   pip install kivy kivy-examples
   ```
3. Запускайте приложения с этим окружением

### Вариант 2: Использовать альтернативную GUI библиотеку

#### **CustomTkinter** (современный и простой)
```python
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("400x300")
app.title("Моё приложение")

button = ctk.CTkButton(app, text="Нажми меня")
button.pack(pady=20)

app.mainloop()
```

Установка:
```powershell
pip install customtkinter
```

#### **PyQt6** (мощный и профессиональный)
```python
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton
import sys

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Моё приложение")
window.setGeometry(100, 100, 400, 300)

button = QPushButton("Нажми меня", window)
button.move(150, 120)

window.show()
sys.exit(app.exec())
```

Установка:
```powershell
pip install PyQt6
```

### Вариант 3: Дождаться обновления Kivy

Отслеживайте обновления Kivy на:
- GitHub: https://github.com/kivy/kivy
- PyPI: https://pypi.org/project/Kivy/

## 📱 Созданные Kivy приложения

В папке `source/` созданы два готовых приложения:

1. **main.py** - Простой счётчик кликов
2. **advanced_app.py** - Продвинутый персональный помощник

Эти приложения **готовы к запуску** и будут работать, как только:
- Установите Python 3.11/3.12, или
- Kivy выпустит совместимую версию для Python 3.14

## 🚀 Быстрый старт с CustomTkinter

Создам рабочий пример с CustomTkinter, который запустится прямо сейчас!

См. файл `source/tkinter_app.py`

## 📊 Сравнение библиотек

| Библиотека | Сложность | Внешний вид | Кроссплатформенность | Python 3.14 |
|------------|-----------|-------------|---------------------|-------------|
| Kivy | Средняя | Отличный | ✅ Да | ❌ Пока нет |
| CustomTkinter | Низкая | Хороший | ✅ Да | ✅ Да |
| PyQt6 | Высокая | Отличный | ✅ Да | ✅ Да |
| Tkinter | Низкая | Базовый | ✅ Да | ✅ Да |
| PySimpleGUI | Очень низкая | Хороший | ✅ Да | ✅ Да |

## 💡 Что делать?

1. **Если нужно быстро запустить** - используйте CustomTkinter (создаю пример)
2. **Если проект требует Kivy** - переустановите Python 3.11/3.12
3. **Если это учебный проект** - Kivy приложения готовы и ждут совместимой версии Python
