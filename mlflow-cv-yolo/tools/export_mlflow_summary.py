import os
import csv
from mlflow.tracking import MlflowClient

TRACKING_URI = os.environ.get('MLFLOW_TRACKING_URI', 'http://localhost:5000')
client = MlflowClient(tracking_uri=TRACKING_URI)

# Try to find the experiment by common names
exp = client.get_experiment_by_name('cv_yolo_tiny') or client.get_experiment_by_name('cv_yolo_tin')
if exp is None:
    # fallback to experiment id 1
    try:
        exp = client.get_experiment('1')
    except Exception:
        raise SystemExit('Experiment not found. Set MLFLOW_TRACKING_URI and ensure experiment exists.')

runs = client.search_runs([exp.experiment_id], order_by=["attributes.start_time DESC"], max_results=1000)

# Collect all metric keys
metric_keys = set()
param_keys = set()
for r in runs:
    metric_keys.update(r.data.metrics.keys())
    param_keys.update(r.data.params.keys())

fieldnames = ['run_id', 'run_name', 'start_time'] + sorted(list(param_keys)) + sorted(list(metric_keys))

out_path = os.path.join('reports', 'mlflow_runs_summary.csv')
os.makedirs('reports', exist_ok=True)

with open(out_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for r in runs:
        row = {k: '' for k in fieldnames}
        row['run_id'] = r.info.run_id
        row['run_name'] = r.data.tags.get('mlflow.runName', '')
        row['start_time'] = r.info.start_time
        for k, v in r.data.params.items():
            row[k] = v
        for k, v in r.data.metrics.items():
            row[k] = v
        writer.writerow(row)

print(f'Exported {len(runs)} runs to {out_path}')
