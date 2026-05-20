# 🏦 Modélisation du Risque d'Attrition (Churn) - Projet Crédit Agricole

## 📌 Contexte et Objectif Métier
L'acquisition d'un nouveau client est nettement plus coûteuse que la fidélisation. L'objectif de ce projet est de fournir aux directeurs d'agences bancaires un outil prédictif capable d'identifier les clients présentant un fort risque de clôture de compte.

Le but final est de générer des listes d'appels ciblées pour les conseillers, accompagnées des raisons probables du départ (taux d'équipement faible, âge, solde inactif) afin de faciliter la rétention commerciale.

## 🛠️ Architecture du Projet
1. **Génération des données :** Création d'une base de 10 000 clients bancaires avec simulation de comportements (Taux d'équipement, Âge, Solde).
2. **Modélisation (Scikit-Learn) :** Entraînement de modèles de classification (Régression Logistique, Random Forest).
3. **Interprétabilité métier :** Extraction des "Feature Importances" pour comprendre mathématiquement pourquoi un client part.

## 🚀 Comment exécuter le projet
1. Installer les dépendances : `pip install -r requirements.txt`
2. Générer la base de données : `python 1_generate_data.py`
3. Lancer l'analyse et l'algorithme : `python 2_churn_model.py`