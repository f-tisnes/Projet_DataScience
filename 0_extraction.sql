-- Extraction SQL des données brutes depuis le Data Warehouse
SELECT 
    ID_Client,
    Age,
    Solde_Compte,
    Nb_Produits,
    Client_Actif,
    A_Quitte_La_Banque
FROM 
    DWH_BANK.Table_Clients
WHERE 
    Statut_Compte = 'Ouvert';