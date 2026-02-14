"""DevMind Personality - Project type analyzer"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from git import Repo
from datetime import datetime
import numpy as np

st.set_page_config(page_title="DevMind Personality", layout="wide")

def analyze_project_personality(path):
    """Анализ типа проекта"""
    repo = Repo(path)
    commits = []
    
    for commit in repo.iter_commits():
        commits.append({
            'author': commit.author.name,
            'date': datetime.fromtimestamp(commit.committed_date),
            'message': commit.message,
            'files': len(commit.stats.files),
            'lines': sum(f['lines'] for f in commit.stats.files.values())
        })
    
    df = pd.DataFrame(commits)
    
    # Метрики
    avg_commit_size = df['lines'].mean()
    commit_frequency = df.groupby(df['date'].dt.date).size().mean()
    author_count = df['author'].nunique()
    
    # Анализ типов
    personality = {
        'avg_commit_size': avg_commit_size,
        'commit_frequency': commit_frequency,
        'author_count': author_count
    }
    
    return df, personality

def get_project_type(personality):
    """Определение типа проекта"""
    size = personality['avg_commit_size']
    freq = personality['commit_frequency']
    authors = personality['author_count']
    
    # Логика определения типа
    if size < 20 and freq > 10:
        return "🚀 Rapid Startup Mode", "Много мелких коммитов, высокая скорость разработки"
    elif size > 200 and freq < 2:
        return "🔧 Legacy Refactor Loop", "Крупные редкие изменения, рефакторинг"
    elif size < 50 and freq < 3:
        return "🧪 Experimental Chaos", "Экспериментальный проект, нестабильный"
    elif size > 100 and freq > 5:
        return "⚙️ Structured Engineer", "Методичная разработка, большие фичи"
    else:
        return "📦 Steady Development", "Стабильная разработка"

# UI
st.title("🧠 DevMind Personality")
st.markdown("Определение типа проекта")

path = st.text_input("Путь к проекту", value=".")

if st.button("Анализировать"):
    with st.spinner("Анализ..."):
        df, personality = analyze_project_personality(path)
        
        # Тип проекта
        ptype, desc = get_project_type(personality)
        
        st.success(f"**Тип проекта:** {ptype}")
        st.info(desc)
        
        # Метрики
        col1, col2, col3 = st.columns(3)
        col1.metric("Средний размер коммита", f"{personality['avg_commit_size']:.0f} строк")
        col2.metric("Частота коммитов", f"{personality['commit_frequency']:.1f}/день")
        col3.metric("Авторов", personality['author_count'])
        
        # Графики
        tab1, tab2, tab3 = st.tabs(["📊 Размер коммитов", "⏰ Время активности", "👥 Авторы"])
        
        with tab1:
            st.subheader("Распределение размеров коммитов")
            fig = px.histogram(df, x="lines", nbins=30, title="Размер коммитов (строк)")
            st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            st.subheader("Активность по часам")
            df['hour'] = df['date'].dt.hour
            hourly = df.groupby('hour').size()
            fig = px.bar(x=hourly.index, y=hourly.values, labels={'x': 'Час', 'y': 'Коммиты'})
            st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
            st.subheader("Вклад авторов")
            author_stats = df.groupby('author').agg({
                'files': 'sum',
                'lines': 'sum'
            }).reset_index()
            fig = px.pie(author_stats, values='lines', names='author', title="Строки по авторам")
            st.plotly_chart(fig, use_container_width=True)
        
        # Технический долг
        st.subheader("📉 Индекс технического долга")
        debt_ratio = (df['lines'] > 100).sum() / len(df) * 100
        st.progress(min(debt_ratio / 100, 1.0))
        st.write(f"Крупных коммитов (>100 строк): {debt_ratio:.1f}%")
