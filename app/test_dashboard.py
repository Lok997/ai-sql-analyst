from app.dashboard import get_dashboard_metrics
metrics = get_dashboard_metrics()

print("KPI Dashboard Metrics:")
print("---------------------")

for key, value in metrics.items():
    print(f"{key}: {value}")