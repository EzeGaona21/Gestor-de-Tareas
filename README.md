# Gestor de Tareas (Python + Tkinter + SQLite)

App de escritorio para administrar tareas, con interfaz gráfica en Tkinter y datos guardados en SQLite.

## Qué hace

- Agregar tareas.
- Marcar tareas como hechas o pendientes.
- Eliminar tareas.
- Guardar todo en `tasks.db` (SQLite), que se crea solo la primera vez.

## Cómo correrlo

Necesitás Python 3.9 o superior. No hace falta instalar dependencias: Tkinter viene con la mayoría de las instalaciones de Python (en Linux puede que tengas que instalar `python3-tk`).

```bash
git clone https://github.com/EzeGaona21/Gestor-de-Tareas.git
cd Gestor-de-Tareas
python main.py
```

## Estructura

```
Gestor-de-Tareas/
├─ main.py           # punto de entrada
├─ ui.py             # interfaz con Tkinter
├─ database.py       # acceso a SQLite
└─ requirements.txt
```

## Ideas para mejorar

- Filtros (hechas / pendientes).
- Edición del título.
- Categorías y fechas límite.
- Exportar a CSV.
- Tests unitarios con pytest.

---

Autor: [Ezequiel Gaona](https://www.linkedin.com/in/ezequielgaona) · [GitHub](https://github.com/EzeGaona21)
