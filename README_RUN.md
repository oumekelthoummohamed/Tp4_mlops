# Instructions d'exécution — TP4 MLflow (Windows PowerShell)

Pré-requis : Docker Desktop installé, Python 3.8+, Git, DVC (optionnel), PowerShell.

1) Forker & cloner
- Sur GitLab : forkez `MLflow-CV-Yolo` dans votre compte.
- En local :

```
git clone <URL_DE_VOTRE_FORK>.git
cd <nom_du_repo>
```

2) Environnement Python (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3) Générer le mini-dataset

```powershell
python tools/make_tiny_person_from_coco128.py
```

4) (Optionnel) Tracker le dataset avec DVC

```powershell
dvc init
dvc add data/tiny_coco -R
git add data/tiny_coco.dvc .gitignore .dvc/ .gitattributes
git commit -m "Track dataset tiny_coco with DVC"
```

5) Démarrer l'infrastructure MLflow + MinIO

```powershell
docker compose up -d
docker compose ps
# logs si besoin
docker compose logs -f mlflow
```

UI MLflow : http://localhost:5000
Console MinIO : http://localhost:9001

6) Pointer les scripts vers le serveur MLflow (PowerShell)

```powershell
$env:MLFLOW_TRACKING_URI = "http://localhost:5000"
```

7) Lancer un run baseline

```powershell
# depuis la racine du projet
python -m src.train_cv --epochs 3 --imgsz 320 --exp-name cv_yolo_tiny
```

8) Lancer la grille de 8 runs (PowerShell)

```powershell
powershell -ExecutionPolicy Bypass -File scripts\run_grid.ps1
```

(Ou depuis CMD) : `scripts\run_grid.cmd`

9) Comparer les runs dans l'UI MLflow
- Ouvrir `http://localhost:5000`, Experiments → `cv_yolo_tiny` (ou All Experiments)
- Sélectionner plusieurs runs → Compare → exporter CSV / captures d'écran

10) Remplir le gabarit de décision
- Fichier à compléter : `reports/templates/decision_template.md`

11) Enregistrer / promouvoir un modèle (exemples)
- Enregistrer via Python (remplacer `<RUN_ID>`)

```python
import mlflow
from mlflow.tracking import MlflowClient
client = MlflowClient()
run_id = "<RUN_ID>"
model_uri = f"runs:/{run_id}/best_model"
registered_model = mlflow.register_model(model_uri, "cv_yolo_tiny_model")
client.transition_model_version_stage(registered_model.name, registered_model.version, "Staging")
```

12) Livrables attendus
- Lien vers votre fork GitLab
- Captures d'écran MLflow (liste des runs, comparaison)
- `reports/templates/decision_template.md` complété
- Capture de la promotion dans le Model Registry

---

Besoin d'aide ? Dites-moi si vous voulez que j'essaie de cloner votre fork directement ici (fournissez l'URL publique), ou que je vous guide pas-à-pas pendant l'exécution des commandes sur votre machine.