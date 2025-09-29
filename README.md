# TaskFlow Scheduler

TaskFlow Scheduler is a Python-based DAG (Directed Acyclic Graph) task scheduler that allows you to define, orchestrate, and visualize tasks with dependencies. The project features:

- **Async Task Execution**: Tasks run asynchronously with retry logic.
- **Dependency Management**: Tasks respect dependencies between each other.
- **Streamlit Dashboard**: Visualize task status and DAG structure in real-time.
- **Flexible Task Definitions**: Supports synchronous and asynchronous tasks.
- **Logging**: Tracks task start, success, and failure.
- **Docker Support**: Run the entire project in a container for portability.

## Features

- Dynamic DAG creation
- Task retries and failure handling
- Real-time updates via Streamlit
- DAG graph visualization using Plotly
- Easy to extend with new tasks
- Optional Docker deployment for environment consistency

## Installation

### Local Setup

```bash
# Clone the repository
git clone <repository-url>
cd taskflow_scheduler

# Create virtual environment
python -m venv venv

# Activate
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Defining Task
python main.py

# Run Streamlit Dashboard
streamlit run dashboard/app.py

## In Separate Terminal (Docker Setup)
# Build Docker image
docker build -t taskflow_scheduler .

# Run Docker container
docker run -p 8501:8501 taskflow_scheduler

#Stop Container
docker ps -a
docker stop <container_id>
docker rm <container_id>
docker rmi <IMAGE>
