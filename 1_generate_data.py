"""
Script 1 : Génération du jeu de données synthétique bancaire.
Objectif : Simuler une extraction depuis un entrepôt de données (Data Warehouse).
"""

import pandas as pd
import numpy as np

def generate_bank_data(n_samples=10000):
    np.random.seed(42)
    
    # Génération des profils clients (Âge, Solde, Équipement)
    customer_id = np.arange(1, n_samples + 1)
    age = np.random.normal(40, 12, n_samples).astype(int)
    age = np.clip(age, 18, 90)
    
    # 30% des clients ont un solde à 0 (comptes inactifs)
    balance = np.where(np.random.rand(n_samples) > 0.3, np.random.normal(50000, 20000, n_samples), 0)
    balance = np.clip(balance, 0, 200000)
    
    # Taux d'équipement (nombre de produits détenus : compte, carte, assurance, etc.)
    num_products = np.random.choice([1, 2, 3, 4], n_samples, p=[0.4, 0.45, 0.1, 0.05])
    
    is_active = np.random.choice([0, 1], n_samples, p=[0.4, 0.6])
    
    # Logique métier : Définir qui quitte la banque (Exited = 1)
    churn_prob = np.full(n_samples, 0.1)
    
    # Règle : Un client avec 1 seul produit a plus de chances de partir
    churn_prob = np.where(num_products == 1, churn_prob + 0.15, churn_prob)
    # Règle : Un client inactif part plus facilement
    churn_prob = np.where(is_active == 0, churn_prob + 0.2, churn_prob)
    # Règle : La tranche 45-60 ans est plus volatile dans cette simulation
    churn_prob = np.where((age > 45) & (age < 60), churn_prob + 0.1, churn_prob)
    
    churn_prob = np.clip(churn_prob, 0, 1)
    exited = np.random.binomial(1, churn_prob)
    
    # Création du tableau de données (DataFrame)
    df = pd.DataFrame({
        'ID_Client': customer_id,
        'Age': age,
        'Solde_Compte': np.round(balance, 2),
        'Nb_Produits': num_products,
        'Client_Actif': is_active,
        'A_Quitte_La_Banque': exited
    })
    
    return df

if __name__ == "__main__":
    print("Extraction des données clients en cours...")
    df_clients = generate_bank_data()
    df_clients.to_csv('base_clients_ca.csv', index=False)
    print("Succès : Fichier 'base_clients_ca.csv' généré avec 10 000 lignes.")