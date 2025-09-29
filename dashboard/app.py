import sys
import os
import asyncio
import nest_asyncio
import streamlit as st
import pandas as pd
import networkx as nx
import plotly.graph_objects as go

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import tasks as dag_tasks
from scheduler.dag import DAG
from scheduler.executor import Executor

nest_asyncio.apply()  # Windows + Streamlit compatibility

# ----------------------------
# Initialize DAG and Executor
# ----------------------------
dag = DAG()
for t in dag_tasks:
    dag.add_task(t, depends_on=getattr(t, "depends_on", []))
executor = Executor(dag)

# ----------------------------
# Streamlit setup
# ----------------------------
st.set_page_config(page_title="TaskFlow Scheduler", layout="wide")
st.title("TaskFlow Scheduler Dashboard")

# Placeholders — graph first, then table
graph_placeholder = st.empty()
status_placeholder = st.empty()

# Status colors
STATUS_COLOR = {"PENDING": "gray", "RUNNING": "blue", "SUCCESS": "green", "FAILED": "red"}

# ----------------------------
# Display legend
# ----------------------------
st.markdown("### Legend")
legend_cols = st.columns(len(STATUS_COLOR))
for i, (status, color) in enumerate(STATUS_COLOR.items()):
    legend_cols[i].markdown(f"<div style='color:{color}; font-weight:bold'>{status}</div>", unsafe_allow_html=True)

# ----------------------------
# Display task status table
# ----------------------------
def display_dashboard():
    data = []
    for task in dag.tasks.values():
        data.append({
            "Task": task.name,
            "Status": task.status,
            "Attempts": task.attempts
        })
    df = pd.DataFrame(data)

    def color_status(val):
        return f"color: {STATUS_COLOR.get(val, 'black')}; font-weight:bold"

    styled = df.style.map(color_status, subset=["Status"])
    status_placeholder.write("### Task Status")
    status_placeholder.dataframe(styled, width='stretch')

# ----------------------------
# Display DAG graph using Plotly
# ----------------------------
def display_graph():
    G = nx.DiGraph()
    for task in dag.tasks.values():
        G.add_node(task.name, status=task.status)
        for dep in getattr(task, "depends_on", []):
            G.add_edge(dep, task.name)

    pos = nx.spring_layout(G, seed=42)

    edge_x = []
    edge_y = []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x += [x0, x1, None]
        edge_y += [y0, y1, None]

    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=1, color='#888'),
        hoverinfo='none',
        mode='lines'
    )

    node_x = []
    node_y = []
    node_text = []
    node_color = []

    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        node_text.append(f"{node} ({G.nodes[node]['status']})")
        node_color.append(STATUS_COLOR.get(G.nodes[node]['status'], 'gray'))

    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=node_text,
        textposition="top center",
        hoverinfo='text',
        marker=dict(
            color=node_color,
            size=30,
            line_width=2
        )
    )

    fig = go.Figure(data=[edge_trace, node_trace],
                    layout=go.Layout(
                        showlegend=False,
                        hovermode='closest',
                        margin=dict(b=20,l=5,r=5,t=40),
                        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        height=800
                    ))
    graph_placeholder.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Run executor and update dashboard
# ----------------------------
async def run_executor():
    while len(executor.completed_tasks) < len(executor.dag.tasks):
        ready_tasks = executor.dag.get_ready_tasks(executor.completed_tasks)
        if ready_tasks:
            # Run tasks asynchronously
            await asyncio.gather(*[task.run() for task in ready_tasks])
            for task in ready_tasks:
                executor.completed_tasks.add(task.name)

        # Display graph first, then dashboard
        display_graph()
        display_dashboard()
        await asyncio.sleep(0.5)

# ----------------------------
# Start Streamlit executor loop
# ----------------------------
asyncio.run(run_executor())
