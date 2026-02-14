"""DevMind Black Box - Problem zone analyzer"""

import streamlit as st
import pandas as pd
import plotly.express as px
from git import Repo
from datetime import datetime
import os

st.set_page_config(page_title="DevMind Black Box", layout="wide")

def get_git_stats(path):
    """Сбор статистики из git"""
    repo = Repo(path)
    stats = []
    
    for commit in repo.iter_commits():
        for file in commit.stats.files:
            stats.append({
                'commit': commit.hexsha[:8],
                'file': file,
                'author': commit.author.name,
                'date': datetime.fromtimestamp(commit.committed_date),
                ' insertions': commit.stats.files[file]['insertions'],
                'deletions': commit.stats.files[file]['deletions'],
                'lines': commit.stats.files[file]['lines']
            })
    
    return pd.DataFrame(stats)

def analyze_problematic_files(df):
    """Анализ проблемных файлов"""
    file_stats = df.groupby('file').agg({
        'commit': 'count',
        'lines': 'sum',
        'insertions': 'sum',
        'deletions': 'sum'
    }).reset_index()
    
    file_stats.columns = ['Файл', 'Коммитов', 'Строк', 'Добавлено', 'Удалено']
    file_stats['Нестабильность'] = (file_stats['Удалено'] + file_stats['Добавлено']) / file_stats['Коммитов']
    
    return file_stats.sort_values('Нестабильность', ascending=False)

# UI
st.title("🕵️ DevMind Black Box")
st.markdown("Анализ проблемных зон проекта")

path = st.text_input("Путь к проекту", value=".")

if os.path.exists(path + "/.git"):
    if st.button("Анализировать"):
        with st.spinner("Сканирование git..."):
            df = get_git_stats(path)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Топ проблемных файлов")
                problematic = analyze_problematic_files(df)
                st.dataframe(problematic.head(20), use_container_width=True)
            
            with col2:
                st.subheader("Нестабильность файлов")
                fig = px.scatter(
                    problematic.head(30),
                    x="Коммитов",
                    y="Нестабильность",
                    size="Строк",
                    hover_name="Файл",
                    color="Нестабильность",
                    color_continuous_scale="Reds"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            st.subheader("Активность по времени")
            daily = df.groupby(df['date'].dt.date).size()
            st.line_chart(daily)
else:
    st.error("❌ Это не git-репозиторий")
