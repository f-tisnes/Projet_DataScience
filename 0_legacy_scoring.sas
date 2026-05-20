/* 
ARCHIVE - ANCIEN MODÈLE DE SCORING STATISTIQUE SAS 
Méthode : Régression Logistique (PROC LOGISTIC)
Problème : Modèle linéaire obsolète, manque de précision sur les comportements complexes.
*/

PROC LOGISTIC DATA=DWH_BANK.CLIENTS_HISTORIQUE DESCENDING;
    MODEL A_Quitte_La_Banque = Age Solde_Compte Nb_Produits Client_Actif;
    STORE OUT=WORK.MODELE_LOGISTIQUE;
RUN;