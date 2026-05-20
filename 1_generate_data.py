"""
ÉTAPE 1 : GÉNÉRATION ET FEATURE ENGINEERING
Outils : Pandas, Numpy
Objectif : Préparer le Dataset pour l'algorithme de Machine Learning.
"""

import pandas as pd
import numpy as np

def preparer_donnees(n_samples=10000):
    print("Génération et préparation du Dataset (Feature Engineering)...")
    np.random.seed(42)
    
    # Simulation des données brutes (issues du SQL)
    df = pd.DataFrame({
        'ID_Client': np.arange(1, n_samples + 1),
        'Age': np.random.normal(40, 12, n_samples).astype(int),
        'Solde_Compte': np.random.normal(50000, 20000, n_samples),
        'Nb_Produits': np.random.choice([1, 2, 3, 4], n_samples, p=[0.4, 0.45, 0.1, 0.05]),
        'Client_Actif': np.random.choice([0, 1], n_samples, p=[0.4, 0.6])
    })

    # Nettoyage Numpy (Gestion des Outliers)
    df['Age'] = np.clip(df['Age'], 18, 90)
    df['Solde_Compte'] = np.where(df['Solde_Compte'] < 0, 0, df['Solde_Compte'])
    
    # Création de la Target (Variable à prédire)
    churn_prob = np.full(n_samples, 0.1)
    churn_prob = np.where(df['Nb_Produits'] == 1, churn_prob + 0.15, churn_prob)
    churn_prob = np.where(df['Client_Actif'] == 0, churn_prob + 0.2, churn_prob)
    df['A_Quitte_La_Banque'] = np.random.binomial(1, np.clip(churn_prob, 0, 1))

    df.to_csv('dataset_ml.csv', index=False)
    print("Dataset prêt pour la modélisation : 'dataset_ml.csv'")

if __name__ == "__main__":
    preparer_donnees()