# DevMind

**Анализатор эволюции и поведения проекта**

## Модули

| Модуль | Описание | Web UI |
|--------|----------|--------|
| [blackbox](./packages/blackbox/) | Black Box Recorder | Streamlit |
| [timelapse](./packages/timelapse/) | Code Time-Lapse Engine | Streamlit + D3.js |
| [personality](./packages/personality/) | Project Personality Analyzer | Streamlit |

## Установка

```bash
# Клонирование
git clone https://github.com/YOUR_USERNAME/devmind.git
cd devmind

# Установка зависимостей (опционально)
pip install -r requirements.txt
```

## Быстрый старт

```bash
# Установка зависимостей
pip install -r requirements.txt

# Главное меню
streamlit run app.py

# Или отдельные модули:
streamlit run packages/blackbox/app.py
streamlit run packages/timelapse/app.py
streamlit run packages/personality/app.py
```

## Архитектура

```
devmind/
├── app.py                 # Главное меню
├── requirements.txt
└── packages/
    ├── blackbox/app.py    # Black Box Recorder (Streamlit)
    ├── timelapse/app.py   # Code Time-Lapse (Streamlit + Pyvis)
    └── personality/app.py # Project Personality (Streamlit)
```

## Технологии

- **Backend**: Python, gitpython, networkx, pandas
- **Frontend**: D3.js, HTML/JS
- **CLI**: Rich, Typer

## Лицензия

MIT
