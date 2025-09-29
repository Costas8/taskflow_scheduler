import logging
import os
from datetime import datetime

# ----------------------------
# Create logs directory if it doesn't exist
# ----------------------------
LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# ----------------------------
# Configure logging
# ----------------------------
log_file = os.path.join(LOG_DIR, f"taskflow_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("TaskFlowLogger")

# ----------------------------
# Helper functions
# ----------------------------
def log_task_start(task_name):
    logger.info(f"Task started: {task_name}")

def log_task_success(task_name):
    logger.info(f"Task completed: {task_name}")

def log_task_failure(task_name, exception):
    logger.error(f"Task failed: {task_name} | Exception: {exception}")

def log_summary(message):
    logger.info(f"SUMMARY: {message}")
