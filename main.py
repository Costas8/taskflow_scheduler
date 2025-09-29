from scheduler.task import Task
from scheduler.dag import DAG
from scheduler.executor import Executor
from sample_tasks import tasks as t

# ----------------------------
# Create all Task objects with dependencies
# ----------------------------
tasks = [
    # Ingestion
    Task("Fetch User Metrics", t.fetch_user_metrics),
    Task("Fetch Product Metrics", t.fetch_product_metrics),
    Task("Fetch Sales Data", t.fetch_sales_data),
    Task("Fetch Marketing Data", t.fetch_marketing_data),
    Task("Fetch Financial Data", t.fetch_financial_data),
    Task("Fetch Customer Feedback", t.fetch_customer_feedback),
    Task("Fetch Inventory Data", t.fetch_inventory_data),
    Task("Fetch Supplier Data", t.fetch_supplier_data),
    Task("Fetch Social Media Data", t.fetch_social_media_data),
    Task("Fetch Website Logs", t.fetch_website_logs),

    # Cleaning
    Task("Clean User Data", t.clean_user_data, depends_on=["Fetch User Metrics"]),
    Task("Clean Product Data", t.clean_product_data, depends_on=["Fetch Product Metrics"]),
    Task("Clean Sales Data", t.clean_sales_data, depends_on=["Fetch Sales Data"]),
    Task("Clean Marketing Data", t.clean_marketing_data, depends_on=["Fetch Marketing Data"]),
    Task("Clean Financial Data", t.clean_financial_data, depends_on=["Fetch Financial Data"]),
    Task("Clean Feedback Data", t.clean_feedback_data, depends_on=["Fetch Customer Feedback"]),
    Task("Clean Inventory Data", t.clean_inventory_data, depends_on=["Fetch Inventory Data"]),
    Task("Clean Supplier Data", t.clean_supplier_data, depends_on=["Fetch Supplier Data"]),
    Task("Clean Social Media Data", t.clean_social_data, depends_on=["Fetch Social Media Data"]),
    Task("Clean Website Logs", t.clean_website_logs, depends_on=["Fetch Website Logs"]),

    # Merge
    Task("Merge User & Product", t.merge_user_product, depends_on=["Clean User Data", "Clean Product Data"]),
    Task("Merge Sales & Marketing", t.merge_sales_marketing, depends_on=["Clean Sales Data", "Clean Marketing Data"]),
    Task("Merge Financial & Feedback", t.merge_financial_feedback, depends_on=["Clean Financial Data", "Clean Feedback Data"]),
    Task("Merge Inventory & Supplier", t.merge_inventory_supplier, depends_on=["Clean Inventory Data", "Clean Supplier Data"]),
    Task("Merge Social & Website", t.merge_social_website, depends_on=["Clean Social Media Data", "Clean Website Logs"]),
    Task("Merge All Datasets", t.merge_all, depends_on=[
        "Merge User & Product",
        "Merge Sales & Marketing",
        "Merge Financial & Feedback",
        "Merge Inventory & Supplier",
        "Merge Social & Website"
    ]),

    # ML / Forecast
    Task("Feature Engineering", t.feature_engineering, depends_on=["Merge All Datasets"]),
    Task("ML Inference", t.ml_inference, depends_on=["Merge All Datasets"]),
    Task("Generate Forecast", t.generate_forecast, depends_on=["Feature Engineering", "ML Inference"]),
    Task("Anomaly Detection", t.anomaly_detection, depends_on=["Generate Forecast"]),
    Task("Sentiment Analysis", t.sentiment_analysis, depends_on=["Generate Forecast"]),
    Task("Churn Prediction", t.churn_prediction, depends_on=["Generate Forecast"]),
    Task("Recommendation Engine", t.recommendation_engine, depends_on=["Generate Forecast"]),
    Task("Risk Analysis", t.risk_analysis, depends_on=["Generate Forecast"]),

    # Dashboard / Notifications
    Task("Update Dashboard", t.update_dashboard, depends_on=["Generate Forecast"]),
    Task("Send Notifications", t.send_notifications, depends_on=["Generate Forecast"]),
    Task("Log Summary", t.log_summary, depends_on=["Update Dashboard", "Send Notifications"]),
    Task("Send Reporting Email", t.send_reporting_email, depends_on=["Log Summary"]),
    Task("Alert Admin", t.alert_admin, depends_on=["Log Summary"]),
    Task("Generate Report", t.generate_report, depends_on=["Log Summary"]),

    # Archiving / Cleanup
    Task("Archive Data", t.archive_data, depends_on=["Merge All Datasets"]),
    Task("Backup Data", t.backup_data, depends_on=["Merge All Datasets"]),
    Task("Cleanup Temp Files", t.cleanup_temp_files, depends_on=["Merge All Datasets"]),
    Task("Data Quality Check", t.quality_check, depends_on=["Merge All Datasets"]),
    Task("Rotate Logs", t.rotate_logs, depends_on=["Merge All Datasets"]),
    Task("Notify Admin", t.notify_admin, depends_on=["Merge All Datasets"]),
    Task("Purge Old Data", t.purge_old_data, depends_on=["Merge All Datasets"]),
    Task("Reconcile Financials", t.reconcile_financials, depends_on=["Merge All Datasets"]),
    Task("Archive Logs", t.archive_logs, depends_on=["Merge All Datasets"]),
    Task("Cleanup Temp DB", t.cleanup_temp_db, depends_on=["Merge All Datasets"])
]

# ----------------------------
# Create DAG and Executor
# ----------------------------
dag = DAG()
for t in tasks:
    dag.add_task(t, depends_on=getattr(t, "depends_on", []))

executor = Executor(dag)

# ----------------------------
# Run DAG
# ----------------------------
if __name__ == "__main__":
    import asyncio, nest_asyncio
    nest_asyncio.apply()
    asyncio.run(executor.run())
