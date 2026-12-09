import pandas as pd

resultats_lycees = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
ips_lycees = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

# Créer le masque pour sélectionner la Bretagne pour les resultats de l'année 2025
mask_resultats_bzh_2025 = (resultats_lycees["libelle_region"] == "BRETAGNE") & (
    resultats_lycees["annee"] == 2025
)
resultats_bretagne = resultats_lycees[mask_resultats_bzh_2025]

# Créer le masque pour sélectionner la Bretagne pour l'IPS de la rentrée 2024-2025
mask_ips_bzh_2025 = (ips_lycees["region_academique"] == "BRETAGNE") & (
    ips_lycees["rentree_scolaire"] == "2024-2025"
)
ips_bretagne = ips_lycees[mask_ips_bzh_2025]
print(len(resultats_bretagne))
print(len(ips_bretagne))
# Fusion des deux fichiers via un merge
lycees_bretagne = resultats_bretagne[["uai", "taux_men_total", "va_men_total"]].merge(
    ips_bretagne[["uai", "secteur", "ips_voie_gt"]],
    on="uai",
)
# J'affiche le nombre de données manquantes par colonnes gardées dans le fichier
print(lycees_bretagne.isna().sum())
# Je compare mon nombre de lignes du fichier fusionné avec le fichier résultat
print(len(lycees_bretagne))
# J'identifie les établissements manquants:
mask_manquants = ~resultats_bretagne["uai"].isin(ips_bretagne["uai"])
lignes_manquantes = resultats_bretagne[mask_manquants]
print(lignes_manquantes[["libelle_uai", "libelle_commune"]])

# moyennes = lycees_bretagne.groupby("secteur")["taux_men_total"].mean()
# print(
#     "Taux de mentions moyen des lycées privés sous contrat :",
#     round(moyennes["privé sous contrat"], 1),
#     "%",
# )
# print("Taux de mentions moyen des lycées publics :", round(moyennes["public"], 1), "%")
# ecart = round((abs(moyennes["privé sous contrat"] - moyennes["public"])), 1)
# print("Écart :", ecart, "points(moyenne des taux des lycées)")
