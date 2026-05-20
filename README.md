Markdown
# 🧠 Data Science & Machine Learning : Prédiction du Churn Bancaire

## 📊 Aperçu du Livrable (Dashboard Exécutif)
*Génération 100% automatisée en Python (HTML/CSS) à destination des directeurs d'agence.*

![Dashboard de Restitution](capture_dashboard.png)

---

## 📌 Contexte Business & Objectifs
Modernisation d'un ancien algorithme de scoring (Régression Logistique sous SAS) vers une architecture Machine Learning moderne en Python. 

L'objectif de ce projet est double :
1. **Améliorer la performance prédictive** en passant d'un modèle statistique linéaire à un algorithme non-linéaire (Random Forest).
2. **Fournir une solution clé en main au métier** via un pipeline automatisé qui extrait les données, entraîne le modèle, et génère un tableau de bord d'aide à la décision prêt à l'emploi.

---

## 🏗️ Workflow Data Science & Architecture

```mermaid
graph TD;
    A[📄 0_legacy_scoring.sas <br> Audit Ancien Modèle] --> B[🗄️ 0_extraction.sql <br> Requête SQL Source];
    B --> C[⚙️ 1_generate_data.py <br> Feature Engineering];
    C --> D[🧠 2_churn_model.py <br> Train/Test & Modélisation ML];
    D --> E[💻 3_generate_dashboard.py <br> Création de l'interface];
    E --> F[🌐 dashboard_restitution.html <br> Livrable Métier];
```
## 🛠️ Compétences Techniques Démontrées
1   Audit & Rétro-ingénierie (SAS & SQL) :
- Compréhension de la logique historique (PROC LOGISTIC).
- Requêtage propre pour préparer le dataset initial.

2   Feature Engineering (Pandas / Numpy) :
- Manipulation de données, gestion des outliers, et création de variables dérivées pertinentes pour l'algorithme.

3   Machine Learning (Scikit-Learn) :
- Séparation Train/Test Split.
- Évaluation et comparaison de modèles (Régression Logistique vs Random Forest).

4   Interprétabilité (Matplotlib / Seaborn) :
- Traduction mathématique des "Feature Importances" pour expliquer les prédictions au métier (Boîte blanche).
    
5   Déploiement Front-End (HTML/CSS intégré) :
- Création d'un rapport exécutif minimaliste généré dynamiquement par un script Python.

## 🚀 Comment exécuter le projet localement
1. Installer les dépendances :
```Bash
pip install -r requirements.txt
```

2. Préparer les données (Feature Engineering) :
```Bash
python 1_generate_data.py
```

3. Entraîner le modèle d'Intelligence Artificielle :
```Bash
python 2_churn_model.py
```

4. Générer le Dashboard métier :
```Bash
python 3_generate_dashboard.py
```

Le fichier dashboard_restitution.html apparaîtra dans le dossier. Double-cliquez dessus pour l'ouvrir dans votre navigateur.
