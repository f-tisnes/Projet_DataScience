"""
ÉTAPE 3 : GÉNÉRATION DU DASHBOARD HTML (RESTITUTION MÉTIER)
Objectif : Design "Executive", minimaliste et professionnel.
"""

import pandas as pd
from datetime import datetime

def generer_html():
    print("Génération du rapport exécutif minimaliste...")
    
    # 1. Chargement des données
    try:
        df = pd.read_csv('scoring_clients.csv')
    except FileNotFoundError:
        print("Erreur : Fichier introuvable. Lancez 2_churn_model.py d'abord.")
        return

    df_top = df.head(15)
    date_jour = datetime.now().strftime("%d %B %Y")

    # 2. Construction personnalisée des lignes du tableau 
    lignes_tableau = ""
    for _, row in df_top.iterrows():
        lignes_tableau += f"""
        <tr>
            <td class="id-client">#{int(row['ID_Client'])}</td>
            <td>{int(row['Age'])} ans</td>
            <td>{int(row['Nb_Produits'])}</td>
            <td><span class="score-alerte">{row['Proba_Churn_%']} %</span></td>
        </tr>
        """

    # 3. Le code HTML avec du CSS sur-mesure (minimaliste et pro)
    html_content = f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <title>Rapport Exécutif - Attrition</title>
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
        <style>
            :root {{
                --bg-color: #f4f4f5;
                --card-bg: #ffffff;
                --text-main: #18181b;
                --text-muted: #71717a;
                --border-light: #e4e4e7;
                --accent-red: #b91c1c;
                --bg-red: #fef2f2;
            }}
            
            body {{
                font-family: 'Inter', sans-serif;
                background-color: var(--bg-color);
                color: var(--text-main);
                margin: 0;
                padding: 40px;
                -webkit-font-smoothing: antialiased;
            }}

            .container {{
                max-width: 1100px;
                margin: 0 auto;
                background-color: var(--card-bg);
                padding: 40px 50px;
                border-radius: 8px;
                box-shadow: 0 1px 3px rgba(0,0,0,0.05);
                border: 1px solid var(--border-light);
            }}

            .header {{
                display: flex;
                justify-content: space-between;
                align-items: flex-end;
                border-bottom: 1px solid var(--border-light);
                padding-bottom: 20px;
                margin-bottom: 40px;
            }}

            .header h1 {{
                margin: 0;
                font-size: 22px;
                font-weight: 600;
                letter-spacing: -0.5px;
            }}

            .header .meta {{
                font-size: 13px;
                color: var(--text-muted);
            }}

            .grid {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 50px;
            }}

            .section-title {{
                font-size: 12px;
                text-transform: uppercase;
                letter-spacing: 1px;
                color: var(--text-muted);
                font-weight: 600;
                margin-bottom: 20px;
            }}

            /* Style de l'image */
            .graph-container img {{
                width: 100%;
                border: 1px solid var(--border-light);
                border-radius: 6px;
                padding: 10px;
            }}

            /* Style du tableau */
            table {{
                width: 100%;
                border-collapse: collapse;
                font-size: 13px;
            }}

            th {{
                text-align: left;
                padding-bottom: 12px;
                color: var(--text-muted);
                font-weight: 500;
                border-bottom: 1px solid var(--border-light);
            }}

            td {{
                padding: 12px 0;
                border-bottom: 1px solid var(--bg-color);
            }}

            .id-client {{
                font-family: monospace;
                color: var(--text-muted);
            }}

            .score-alerte {{
                color: var(--accent-red);
                background-color: var(--bg-red);
                padding: 4px 8px;
                border-radius: 4px;
                font-weight: 600;
                font-size: 12px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div>
                    <h1>Rapport Exécutif d'Attrition</h1>
                    <div class="meta">Modèle de prédiction Random Forest</div>
                </div>
                <div class="meta">Généré le {date_jour}</div>
            </div>
            
            <div class="grid">
                <!-- Colonne de gauche -->
                <div class="graph-container">
                    <div class="section-title">Interprétabilité du modèle</div>
                    <img src="graphique_feature_importance.png" alt="Feature Importance">
                </div>

                <!-- Colonne de droite -->
                <div>
                    <div class="section-title">Liste de rétention prioritaire (Top 15)</div>
                    <table>
                        <thead>
                            <tr>
                                <th>ID Client</th>
                                <th>Âge</th>
                                <th>Produits</th>
                                <th>Risque de départ</th>
                            </tr>
                        </thead>
                        <tbody>
                            {lignes_tableau}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    # 4. Sauvegarde
    chemin_html = "dashboard_restitution.html"
    with open(chemin_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f" Dashboard généré : '{chemin_html}'")

if __name__ == "__main__":
    generer_html()