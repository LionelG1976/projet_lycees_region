import matplotlib.pyplot as plt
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
print()
# J'affiche le nombre de données manquantes par colonne gardée dans le fichier
print("Nombre de valeurs manquantes par colonne :", lycees_bretagne.isna().sum())
# Je compare mon nombre de lignes du fichier fusionné avec le fichier résultat
print()
print("Nombre de lyçées sur lequel se porte l'étude:", len(lycees_bretagne))
# J'identifie les établissements manquants:
mask_manquants = ~resultats_bretagne["uai"].isin(ips_bretagne["uai"])
lignes_manquantes = resultats_bretagne[mask_manquants]
print()
print(
    "Lyçée non pris en compte dans l'étude:",
    lignes_manquantes[["libelle_uai", "libelle_commune"]],
)
# Je créé les masques pour déterminer le nombre par type de secteur
mask_public = lycees_bretagne["secteur"] == "public"
mask_privee = lycees_bretagne["secteur"] == "privé sous contrat"
lycees_publiques_bretons = lycees_bretagne[mask_public]
lycees_prives_bretons = lycees_bretagne[mask_privee]
# J'affiche le résultat indiquant le nombre de lyçée par secteur
print()
print(f"Nombre de lyçées publics en Bretagne : {len(lycees_publiques_bretons)}")
print(f"Nombre de lyçées privés en Bretagne : {len(lycees_prives_bretons)}")

# Calcul du taux de mention moyen
moyennes = round(lycees_bretagne.groupby("secteur")["taux_men_total"].mean(), 2)
print()
print("Taux de mention moyen en lyçées publics bretons:", moyennes["public"])
print("Taux de mention moyen en lyçées privés bretons:", moyennes["privé sous contrat"])

# Calcul de l'IPS moyen
moyennes = round(lycees_bretagne.groupby("secteur")["ips_voie_gt"].mean(), 2)
print()
print("IPS moyen en lyçées publics bretons:", moyennes["public"])
print("IPS moyen en lyçées privés bretons:", moyennes["privé sous contrat"])

# Calcul de la valeur ajoutée moyenne
moyennes = round(lycees_bretagne.groupby("secteur")["va_men_total"].mean(), 2)
print()
print("Valeur ajoutée moyenne en lyçées publics bretons:", moyennes["public"])
print(
    "Valeur ajoutée moyenne en lyçées privés bretons:", moyennes["privé sous contrat"]
)
print()
# Graphiques

plt.scatter(
    lycees_publiques_bretons["ips_voie_gt"],
    lycees_publiques_bretons["taux_men_total"],
    color="red",
    label="public",
)
plt.scatter(
    lycees_prives_bretons["ips_voie_gt"],
    lycees_prives_bretons["taux_men_total"],
    color="blue",
    label="privé",
)

plt.legend()
plt.xlabel("IPS")
plt.ylabel("Taux de mentions")
plt.title("IPS et tx de mentions des lyçées bretons")
plt.savefig("nuage_points.png")
plt.show()
