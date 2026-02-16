---
tags: [python, syntax, multiline]
aliases: ["Многострочные операторы", "Line Continuation"]
---

[[Manual/Readme|Вернуться в главное Меню]]
[[Manual/Basic _Syntax|Раздел: Синтаксис]]

# Многострочные операторы Python

Операторы обычно заканчиваются переводом строки. Для переноса можно использовать `\`.

```python
total = 1 + 2 + 3 + \
    4 + 5
```

Внутри `[]`, `{}` или `()` символ продолжения строки не нужен.

```python
days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
]
```
