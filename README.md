# 📝 Gestor de Tareas en Python (Tkinter + SQLite)

Aplicación de escritorio simple y elegante para administrar tareas. Guarda la información en **SQLite** y ofrece una interfaz gráfica con **Tkinter**.

## ✨ Funcionalidades
- Agregar nuevas tareas
- Marcar tareas como hechas / pendientes
- Eliminar tareas
- Persistencia en `tasks.db` (SQLite)

## 🚀 Ejecutar
1. Descargá y descomprimí el ZIP.
2. Asegurate de tener **Python 3.9+**.
3. Abrí una terminal en la carpeta del proyecto y ejecutá:
   ```bash
   python main.py
   ```

> 💡 Tkinter viene incluido en la mayoría de instalaciones de Python. En Linux puede que necesites instalar `python3-tk` con tu gestor de paquetes.

## 📂 Estructura
```
todo-app-python/
├─ main.py
├─ ui.py
├─ database.py
├─ requirements.txt
└─ tasks.db (se genera automáticamente)
```

## 🧩 Ideas para mejorar
- Filtros (hechas / pendientes)
- Edición de título
- Categorías y fechas límite
- Exportar a CSV
- Tests unitarios (pytest)

## 📜 Licencia
MIT
