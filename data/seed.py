import random
from datetime import datetime, timedelta
from pymongo import MongoClient

# 1. Connexion à MongoDB local
client = MongoClient("mongodb://localhost:27017/")
db = client["gestion_location_libreville"]

# Nettoyage de la base pour repartir à zéro
db.clients.drop()
db.vehicules.drop()
db.locations.drop()

print("⏳ Génération des données avec le format téléphone +241 en cours...")

# --- DONNÉES LOCALES GABONAISES ---
noms_gabonais = ["Nguema", "Mba", "Obame", "Bongo", "Ondo", "Nzoghe", "Moussavou", "Koumba", "Ndong", "Bekale", "Idoundou", "Minko", "Bouassa", "Emane", "Essone"]
prenoms_gabonais = ["Christian", "Yann", "Syntyche", "Junior", "Grâce", "Preston", "Arnaud", "Inès", "Loïc", "Davy", "Murielle", "Teddy", "Marielle", "Rodrigue"]
prefixes_tel = ["65", "66", "62", "74", "77", "76"] # Préfixes Airtel et Moov sans le 0 pour le format international
quartiers_libreville = ["Akanda", "Owendo", "Nzeng-Ayong", "Louis", "Avenue de Cointet", "Gros-Bouquet", "Charbonnages", "Plein-Ciel", "Alibandeng"]

# --- 2. Génération des 50 Véhicules ---
liste_marques = ["Toyota", "Mitsubishi", "Hyundai", "Suzuki", "Nissan"]
liste_images = ["images/Toyota.jpg","images/Mitsubishi.jpg","images/Hyundai.jpg","images/Suzuki.jpg","images/Nissan.jpg"]
liste_modeles = {
    "Toyota": ["Prado", "Hilux", "Yaris"],
    "Mitsubishi": ["Pajero", "L200"],
    "Hyundai": ["Tucson", "Santa Fe", "Elantra"],
    "Suzuki": ["Grand Vitara", "Swift"],
    "Nissan": ["Patrol", "Navara"],
}
categories = ["SUV", "Pick-up", "Citadine", "Berline"]
tarifs = [35000, 45000, 60000, 85000, 120000]

vehicules_inseres = []

for _ in range(50):
    marque = random.choice(liste_marques)
    modele = random.choice(liste_modeles[marque])
    prix_journalier = random.choice(tarifs)

    vehicule = {
        "immatriculation": f"LBV-{random.randint(2020, 2026)}-{chr(random.randint(65, 90))}{chr(random.randint(65, 90))}",
        "marque": marque,
        "modele": modele,
        "categorie": random.choice(categories),
        "annee": random.randint(2018, 2025),
        "prixJournalier": prix_journalier,
        "statut": random.choice(["disponible", "loué", "en maintenance"]),
        "kilometrage": random.randint(15000, 120000),
        "localisation": "Libreville",
        "image": random.choices(liste_images)
    }
    result = db.vehicules.insert_one(vehicule)
    vehicule["_id"] = result.inserted_id
    vehicules_inseres.append(vehicule)


# --- 3. Génération des 200 Clients ---
clients_inseres = []

for _ in range(200):
    nom = random.choice(noms_gabonais)
    prenom = random.choice(prenoms_gabonais)
    
    # Génération du numéro au format international strict : +241 74 00 00 00
    telephone_int = f"+241 {random.choice(prefixes_tel)} {random.randint(10, 99)} {random.randint(10, 99)} {random.randint(10, 99)}"
    
    client_doc = {
        "nom": nom,
        "prenom": prenom,
        "telephone": telephone_int,
        "email": f"{prenom.lower()}.{nom.lower()}@gmail.com",
        "numeroPermis": f"GA-{random.randint(10000, 99999)}",
        "adresse": {
            "quartier": random.choice(quartiers_libreville),
            "ville": "Libreville"
        }
    }
    result = db.clients.insert_one(client_doc)
    client_doc["_id"] = result.inserted_id
    clients_inseres.append(client_doc)


# --- 4. Génération des 1000 Locations ---
base_date = datetime(2026, 1, 1)

for _ in range(1000):
    client_choisi = random.choice(clients_inseres)
    vehicule_choisi = random.choice(vehicules_inseres)

    jours_au_hasard = random.randint(0, 150)
    date_debut = base_date + timedelta(days=jours_au_hasard, hours=random.randint(8, 10))
    nombre_jours = random.randint(2, 7) 
    date_fin = date_debut + timedelta(days=nombre_jours)

    prix_j = vehicule_choisi["prixJournalier"]
    montant_total = prix_j * nombre_jours

    location = {
        "clientId": client_choisi["_id"],
        "vehiculeId": vehicule_choisi["_id"],
        "dateDebut": date_debut,
        "dateFin": date_fin,
        "nombreJours": nombre_jours,
        "statut": random.choice(["terminée", "en cours", "confirmée"]),
        "facture": {
            "prixJournalier": prix_j,
            "montantTotal": montant_total,
            "modePaiement": random.choice(["Mobile Money", "Espèces", "Carte Bancaire"]),
            "statutPaiement": random.choice(["payé", "en attente"])
        }
    }
    db.locations.insert_one(location)

print("✅ Terminé ! Le format +241 est appliqué avec succès sur l'ensemble des clients.")
