"""DevMind Time-Lapse - Project evolution visualizer"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from git import Repo
from datetime import datetime
import networkx as nx
from pyvis.network import Network
import tempfile
import os

st.set_page_config(page_title="DevMind Time-Lapse", layout="wide")

def get_commit_timeline(path):
    """Timeline коммитов"""
    repo = Repo(path)
    commits = []
    
    for commit in repo.iter_commits():
        commits.append({
            'hexsha': commit.hexsha[:8],
            'message': commit.message.split('\n')[0],
            'author': commit.author.name,
            'date': datetime.fromtimestamp(commit.committed_date),
            'files_count': len(commit.stats.files),
            'lines_changed': sum(f['lines'] for f in commit.stats.files.values())
        })
    
    return pd.DataFrame(commits)

def build_commit_graph(path):
    """Построение графа коммитов"""
    repo = Repo(path)
    G = nx.DiGraph()
    
    for commit in repo.iter_commits():
        G.add_node(
            commit.hexsha[:8],
            label=commit.hexsha[:8],
            title=commit.message.split('\n')[0],
            group=commit.author.name,
            date=datetime.fromtimestamp(commit.committed_date)
        )
        
        for parent in commit.parents:
            G.add_edge(commit.hexsha[:8], parent.hexsha[:8])
    
    return G

# UI
st.title("🎬 DevMind Time-Lapse")
st.markdown("Визуализация развития проекта")

path = st.text_input("Путь к проекту", value=".")

if os.path.exists(path + "/.git"):
    if st.button("Визуализировать"):
        with st.spinner("Построение графа..."):
            commits = get_commit_timeline(path)
            G = build_commit_graph(path)
            
            tab1, tab2, tab3 = st.tabs(["📊 Timeline", "🌐 Граф", "🔥 Heatmap"])
            
            with tab1:
                st.subheader("Активность по времени")
                fig = px.scatter(
                    commits,
                    x="date",
                    y="lines_changed",
                    size="files_count",
                    color="author",
                    hover_data=['message'],
                    title="Активность коммитов"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with tab2:
                st.subheader("Граф коммитов")
                # Pyvis HTML
                net = Network(height="600px", width="100%", bgcolor="#222", font_color="white")
                net.from_nx(G)
                
                with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
                    net.save_graph(f.name)
                    html_path = f.name
                
                with open(html_path, 'r') as f:
                    html_content = f.read()
                
                st.components.v1.html(html_content, height=600)
                os.unlink(html_path)
            
            with tab3:
                st.subheader("Heatmap активности")
                commits['hour'] = commits['date'].dt.hour
                commits['day'] = commits['date'].dt.day_name()
                
                pivot = commits.groupby(['day', 'hour']).size().unstack(fill_value=0)
                fig = px.imshow(
                    pivot,
                    labels=dict(x="Hour", y="Day", color="Commits"),
                    color_continuous_scale="Viridis"
                )
                st.plotly_chart(fig, use_container_width=True)
else:
    st.error("❌ Это не git-репозиторий")
