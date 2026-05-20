"""
ÉTAPE 2 : MODÉLISATION MACHINE LEARNING ET INTERPRÉTATION
Outils : Scikit-Learn, Matplotlib, Seaborn
Objectif : Remplacer l'ancien modèle SAS, évaluer les métriques et expliquer les résultats.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    # 1. Chargement des données
    try:
        df = pd.read_csv('dataset_ml.csv')
    except FileNotFoundError:
        print("Erreur : Lancez 1_generate_data.py d'abord.")
        return
    
    X = df.drop(columns=['ID_Client', 'A_Quitte_La_Banque'])
    y = df['A_Quitte_La_Banque']

    # 2. Séparation Train / Test (Méthode de validation Data Science)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 3. Modèle de référence (Reproduction de l'ancien modèle SAS)
    print("--- ÉVALUATION DES MODÈLES ---")
    modele_baseline = LogisticRegression(max_iter=1000)
    modele_baseline.fit(X_train, y_train)
    acc_baseline = accuracy_score(y_test, modele_baseline.predict(X_test))
    print(f"Précision de l'ancien modèle linéaire (Type SAS) : {acc_baseline * 100:.1f}%")

    # 4. Nouveau Modèle (Random Forest)
    modele_rf = RandomForestClassifier(n_estimators=100, random_state=42)
    modele_rf.fit(X_train, y_train)
    predictions_rf = modele_rf.predict(X_test)
    acc_rf = accuracy_score(y_test, predictions_rf)
    print(f"Précision du nouveau modèle (Random Forest)      : {acc_rf * 100:.1f}%\n")

    # 5. Interprétabilité du Modèle (Feature Importance)
    print("Génération du graphique d'explicabilité...")
    importance = pd.DataFrame({
        'Feature': X.columns,
        'Importance': modele_rf.feature_importances_
    }).sort_values(by='Importance', ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(
        x='Importance', 
        y='Feature', 
        data=importance, 
        hue='Feature', 
        palette='viridis', 
        legend=False
    )
    plt.title("Importance des Variables (Random Forest)", fontsize=14, fontweight='bold')
    plt.xlabel("Poids dans la décision de l'algorithme", fontsize=12)
    plt.ylabel("Variables", fontsize=12)
    plt.tight_layout()
    
    chemin_image = 'graphique_feature_importance.png'
    plt.savefig(chemin_image, dpi=300)
    print(f" Graphique sauvegardé : '{chemin_image}'")

    # 6. Déploiement : Scoring des clients
    df['Proba_Churn_%'] = (modele_rf.predict_proba(X)[:, 1] * 100).round(1)
    df.sort_values(by='Proba_Churn_%', ascending=False).head(50).to_csv('scoring_clients.csv', index=False)
    print(" Fichier de scoring exporté : 'scoring_clients.csv'")

if __name__ == "__main__":
    main()