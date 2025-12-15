# Gabarit de décision — Promotion de modèle

**Contexte :**
- Projet : `mlflow-cv-yolo`
- Expérience : `cv_yolo_tiny`
- Date : <!-- à remplir -->

**Résumé des runs examinés :**
- Nombre de runs comparés : <!-- ex: 8 -->
- Principales métriques comparées : mAP@50, mAP@50-95, précision, rappel, taille du modèle, latence inference.

**POUR (arguments en faveur de la promotion)**
- 1. Performance (mAP@50 / mAP50-95) : <!-- Ex : Run X : mAP@50 = 0.72 -->
- 2. Précision / rappel équilibrés : <!-- ex -->
- 3. Taille du modèle et latence compatibles avec la cible : <!-- ex -->
- 4. Reproductibilité (DVC + artefacts MLflow présents)

**CONTRE (arguments contre la promotion)**
- 1. Risque de surapprentissage (gap entre train/val) : <!-- ex -->
- 2. Coût d'inférence (latence / CPU/GPU) trop élevé
- 3. Instabilité entre seeds (variance importante)

**Compromis performance / latence / coût**
- Performance maximale : Run `<!-- id -->` avec mAP@50 = `<!-- -->` mais latence `<!-- -->`.
- Performance raisonnable & latence basse : Run `<!-- id -->` (choix recommandé si l'environnement cible est contraint en latence).

**Risques opérationnels**
- Dépendances non figées dans l'image d'exécution.
- Pas de tests d'intégration du modèle en endpoint.
- Jeu de données trop petit → risque de mauvaise généralisation.

**Décision finale**
- Promouvoir ? (POUR / CONTRE) : <!-- Choix -->
- Modèle choisi : `<!-- model name / run_id -->`
- Justification courte : <!-- 2–3 lignes -->

**Actions recommandées après promotion**
- 1. Effectuer tests d'intégration sur environnement staging.
- 2. Mesurer latence réelle sur hardware cible.
- 3. Mettre en place pipeline CI pour déclencher promotions automatisées (optionnel).

---

**Références & captures**
- Lien UI MLflow : `http://localhost:5000`
- Export CSV comparatif : `<!-- chemin ou lien -->`
- Captures d'écran jointes : `runs_list.png`, `compare.png`, `model_registry.png`


**Snippet pour enregistrer / promouvoir via Python (exécuter depuis l'environnement avec `MLFLOW_TRACKING_URI` défini)**

```python
import mlflow
from mlflow.tracking import MlflowClient

client = MlflowClient()
# Exemple : enregistrer un artefact de run comme modèle dans le registry
run_id = "<RUN_ID_A_CHANGER>"
model_uri = f"runs:/{run_id}/best_model"
# Enregistrer (nommer le modèle dans le registry)
registered_model = mlflow.register_model(model_uri, "cv_yolo_tiny_model")
print(registered_model.name, registered_model.version)

# Promouvoir en Staging (attendre que la version soit READY)
client.transition_model_version_stage(
    name=registered_model.name,
    version=registered_model.version,
    stage="Staging",
    archive_existing_versions=False,
)
```

Remplacez `<RUN_ID_A_CHANGER>` par l'ID du run choisi. Utilisez l'UI MLflow si vous préférez l'interface graphique.
