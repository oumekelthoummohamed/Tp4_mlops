import os
import time
import mlflow
from mlflow.tracking import MlflowClient

TRACKING_URI = os.environ.get('MLFLOW_TRACKING_URI', 'http://localhost:5000')
client = MlflowClient(tracking_uri=TRACKING_URI)

MODEL_NAME = 'cv_yolo_tiny_model'
RUN_ID = 'e2be483b2e804d82b4afb3dfbf5b937f'
ARTIFACT_PATH = f"runs:/{RUN_ID}/weights/best.pt"

print('Tracking URI:', TRACKING_URI)
print('Registering model from', ARTIFACT_PATH)

registered_model = mlflow.register_model(ARTIFACT_PATH, MODEL_NAME)
print('Registered model name:', registered_model.name, 'version:', registered_model.version)

# Wait for registration to be READY
for i in range(30):
    mv = client.get_model_version(MODEL_NAME, registered_model.version)
    status = mv.status
    print(f'Poll {i}: model version status = {status}')
    if status == 'READY':
        break
    time.sleep(1)

print('Transitioning to Staging...')
client.transition_model_version_stage(name=MODEL_NAME, version=registered_model.version, stage='Staging', archive_existing_versions=False)
print('Promotion done: model', MODEL_NAME, 'version', registered_model.version, '-> Staging')
