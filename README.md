# Maintenance prédictive des moteurs NASA C-MAPSS (MLflow)

Module : Statistiques et Machine Learning pour la Data, EST Tétouan, S5, 2026/2027
Équipe : A et B

## Problématique
Prédire la RUL (Remaining Useful Life) d'un moteur d'avion, c'est-à-dire le nombre de
cycles restants avant la panne, à partir de 21 capteurs et 3 réglages. Problème de régression.

## Dataset
NASA C-MAPSS, sous-ensemble FD001 (NASA Prognostics Data Repository).
Fichiers : `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` à placer dans `data/raw/`.
Source : <lien officiel à compléter>

## Installation
Python : <version à compléter>

    python -m venv venv
    venv\Scripts\activate          # Windows  (Linux/macOS : source venv/bin/activate)
    pip install -r requirements.txt

## Exécution
    dvc pull                       # récupérer les données (si remote configuré)
    dvc repro                      # génère data/processed/train.csv et test_last.csv
    python src/train.py            # entraînement + suivi MLflow
    mlflow ui --backend-store-uri sqlite:///mlflow.db
    python src/register.py         # enregistre le meilleur modèle (alias champion)
    python src/predict.py          # prédiction avec le modèle enregistré

## Structure
- `src/` : code (config, data, evaluate, split, pipeline, train, register, predict)
- `notebooks/01_eda.ipynb` : analyse exploratoire
- `data/raw/` (versionné par DVC), `data/processed/` (sortie DVC)
- `reports/figures/` : figures

## Reproductibilité
SEED = 42 (`src/config.py`), versions figées dans `requirements.txt`, données versionnées avec DVC.
