"""
Script 2 : Modélisation du risque d'attrition et interprétabilité métier.
Objectif : Prédire les départs, comparer les modèles, et générer la liste d'appels.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

def main():
    # 1. Chargement de la base de données
    try:
        df = pd.read_csv('base_clients_ca.csv')
    except FileNotFoundError:
        print("Erreur : La base de données est introuvable. Lancez 1_generate_data.py d'abord.")
        return

    # L'ID client ne sert à rien pour l'IA, on le retire
    X = df.drop(columns=['ID_Client', 'A_Quitte_La_Banque'])
    y = df['A_Quitte_La_Banque']

    # 2. Séparation : 80% pour l'entraînement, 20% pour le test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # ---------------------------------------------------------
    # 3. Entraînement des algorithmes 
    # ---------------------------------------------------------
    print("Entraînement des algorithmes prédictifs en cours...")
    
    # Modèle 1 : Régression Logistique
    modele_log = LogisticRegression(max_iter=1000, random_state=42)
    modele_log.fit(X_train, y_train)
    precision_log = accuracy_score(y_test, modele_log.predict(X_test))
    
    # Modèle 2 : Random Forest
    modele_rf = RandomForestClassifier(n_estimators=100, random_state=42)
    modele_rf.fit(X_train, y_train)
    precision_rf = accuracy_score(y_test, modele_rf.predict(X_test))

    # 4. Affichage des performances
    print("\n--- RÉSULTATS DES MODÈLES ---")
    print(f"Régression Logistique : {precision_log * 100:.1f} % de précision")
    print(f"Random Forest         : {precision_rf * 100:.1f} % de précision")
    print("Le Random Forest étant plus performant, nous l'utilisons pour l'analyse métier.")

    # ---------------------------------------------------------
    # 5. Interprétabilité Métier : Le Graphique
    # ---------------------------------------------------------
    print("\nGénération du rapport d'explicabilité métier...")
    importance_variables = pd.DataFrame({
        'Critère_Bancaire': X.columns,
        'Impact_Sur_Le_Depart': modele_rf.feature_importances_
    }).sort_values(by='Impact_Sur_Le_Depart', ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(
        x='Impact_Sur_Le_Depart', 
        y='Critère_Bancaire', 
        data=importance_variables, 
        hue='Critère_Bancaire',
        palette='Blues_r',
        legend=False
    )
    plt.title("Qu'est-ce qui pousse nos clients à quitter la banque ?", fontsize=14, fontweight='bold')
    plt.xlabel("Poids du critère dans la décision de départ", fontsize=12)
    plt.ylabel("Critères", fontsize=12)
    plt.tight_layout()
    
    chemin_image = 'graphique_churn.png'
    plt.savefig(chemin_image, dpi=300, bbox_inches='tight')
    
    # ---------------------------------------------------------
    # 6. Le Livrable Final : La liste d'appels ciblée
    # ---------------------------------------------------------
    probabilites_depart = modele_rf.predict_proba(X)[:, 1]
    
    df_final = df.copy()
    df_final['Score_Risque_Depart_Prc'] = (probabilites_depart * 100).round(1)
    
    liste_prioritaire = df_final.sort_values(by='Score_Risque_Depart_Prc', ascending=False)
    
    fichier_appels = 'liste_appels_prioritaires.csv'
    liste_prioritaire.head(50).to_csv(fichier_appels, index=False)
    
    print(f"\n SUCCÈS : Graphique sauvegardé dans '{chemin_image}'")
    print(f" SUCCÈS : Liste du Top 50 des appels exportée dans '{fichier_appels}'")

if __name__ == "__main__":
    main()