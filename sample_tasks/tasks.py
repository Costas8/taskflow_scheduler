import asyncio
import random

# Generic async simulated task
async def simulate_task(name, fail_rate=0.1, min_time=0.5, max_time=1.5):
    """Async simulated task with optional failure"""
    duration = random.uniform(min_time, max_time)
    await asyncio.sleep(duration)
    if random.random() < fail_rate:
        raise Exception(f"Random failure in task: {name}")
    print(f"{name} completed")

# ----------------------------
# Ingestion tasks
# ----------------------------
async def fetch_user_metrics(): await simulate_task("Fetch User Metrics", fail_rate=0.1)
async def fetch_product_metrics(): await simulate_task("Fetch Product Metrics", fail_rate=0.1)
async def fetch_sales_data(): await simulate_task("Fetch Sales Data", fail_rate=0.1)
async def fetch_marketing_data(): await simulate_task("Fetch Marketing Data", fail_rate=0.1)
async def fetch_financial_data(): await simulate_task("Fetch Financial Data", fail_rate=0.1)
async def fetch_customer_feedback(): await simulate_task("Fetch Customer Feedback", fail_rate=0.1)
async def fetch_inventory_data(): await simulate_task("Fetch Inventory Data", fail_rate=0.1)
async def fetch_supplier_data(): await simulate_task("Fetch Supplier Data", fail_rate=0.1)
async def fetch_social_media_data(): await simulate_task("Fetch Social Media Data", fail_rate=0.15)
async def fetch_website_logs(): await simulate_task("Fetch Website Logs", fail_rate=0.1)

# ----------------------------
# Cleaning tasks
# ----------------------------
async def clean_user_data(): await simulate_task("Clean User Data", fail_rate=0.15)
async def clean_product_data(): await simulate_task("Clean Product Data", fail_rate=0.15)
async def clean_sales_data(): await simulate_task("Clean Sales Data", fail_rate=0.15)
async def clean_marketing_data(): await simulate_task("Clean Marketing Data", fail_rate=0.1)
async def clean_financial_data(): await simulate_task("Clean Financial Data", fail_rate=0.15)
async def clean_feedback_data(): await simulate_task("Clean Feedback Data", fail_rate=0.15)
async def clean_inventory_data(): await simulate_task("Clean Inventory Data", fail_rate=0.1)
async def clean_supplier_data(): await simulate_task("Clean Supplier Data", fail_rate=0.1)
async def clean_social_data(): await simulate_task("Clean Social Media Data", fail_rate=0.15)
async def clean_website_logs(): await simulate_task("Clean Website Logs", fail_rate=0.1)

# ----------------------------
# Merge tasks
# ----------------------------
async def merge_user_product(): await simulate_task("Merge User & Product", fail_rate=0.1)
async def merge_sales_marketing(): await simulate_task("Merge Sales & Marketing", fail_rate=0.1)
async def merge_financial_feedback(): await simulate_task("Merge Financial & Feedback", fail_rate=0.1)
async def merge_inventory_supplier(): await simulate_task("Merge Inventory & Supplier", fail_rate=0.1)
async def merge_social_website(): await simulate_task("Merge Social & Website", fail_rate=0.1)
async def merge_all(): await simulate_task("Merge All Datasets", fail_rate=0.05)

# ----------------------------
# ML / Forecast
# ----------------------------
async def feature_engineering(): await simulate_task("Feature Engineering", fail_rate=0.1)
async def ml_inference(): await simulate_task("ML Inference", fail_rate=0.15)
async def generate_forecast(): await simulate_task("Generate Forecast", fail_rate=0.1)
async def anomaly_detection(): await simulate_task("Anomaly Detection", fail_rate=0.15)
async def sentiment_analysis(): await simulate_task("Sentiment Analysis", fail_rate=0.1)
async def churn_prediction(): await simulate_task("Churn Prediction", fail_rate=0.15)
async def recommendation_engine(): await simulate_task("Recommendation Engine", fail_rate=0.1)
async def risk_analysis(): await simulate_task("Risk Analysis", fail_rate=0.15)

# ----------------------------
# Dashboard / Notifications
# ----------------------------
async def update_dashboard(): await simulate_task("Update Dashboard", fail_rate=0.05)
async def send_notifications(): await simulate_task("Send Notifications", fail_rate=0.05)
async def log_summary(): await simulate_task("Log Summary", fail_rate=0.05)
async def send_reporting_email(): await simulate_task("Send Reporting Email", fail_rate=0.05)
async def alert_admin(): await simulate_task("Alert Admin", fail_rate=0.05)
async def generate_report(): await simulate_task("Generate Report", fail_rate=0.05)

# ----------------------------
# Archiving / Cleanup
# ----------------------------
async def archive_data(): await simulate_task("Archive Data", fail_rate=0.05)
async def backup_data(): await simulate_task("Backup Data", fail_rate=0.05)
async def cleanup_temp_files(): await simulate_task("Cleanup Temp Files", fail_rate=0.05)
async def quality_check(): await simulate_task("Data Quality Check", fail_rate=0.05)
async def rotate_logs(): await simulate_task("Rotate Logs", fail_rate=0.05)
async def notify_admin(): await simulate_task("Notify Admin", fail_rate=0.05)
async def purge_old_data(): await simulate_task("Purge Old Data", fail_rate=0.05)
async def reconcile_financials(): await simulate_task("Reconcile Financials", fail_rate=0.05)
async def archive_logs(): await simulate_task("Archive Logs", fail_rate=0.05)
async def cleanup_temp_db(): await simulate_task("Cleanup Temp DB", fail_rate=0.05)
