# GESTION DE FLOTTE ET LOCATION DE VEHICULES

## Présentation

Ce projet consiste à développer une application de gestion de flotte et de véhicules
basé sur MongoDB.
L'objectif est de permettre à une société de location de véhicules située à Libreville de gérer efficacement sa flotte, ses clients et ses réservations.
Cette application doit permettre:

- la gestion des véhicules ;
- la gestion des clients ;
- la création et le suivi des locations ;
- la gestion des retours et des états des lieux ;
- le calcul des factures ;
- la recherche des véhicules disponibles selon une période donnée.

## Les membres du groupe

- MAMEGUI IBINGA Snela Yhessi
- NSA MEZUI Casandra
- NGUEMA ESSIMA Chiny

## Contexte métier

Une société de location de véhicules basée à Libreville dispose d’environ 50 voitures, compte 200 clients et effectue près de 30 locations chaque jour.
Notre application doit répondre aux besoins suivants :

- connaître la disponibilité des véhicules en temps réel ;
- enregistrer les réservations ;
- éviter les conflits de réservation ;
- gérer les retours de véhicules ;
- suivre l'état des véhicules ;
- générer les factures liées aux locations.

## Prérequis

Pour exécuter ce projet nous avons installé :

- MongoDB : système de gestion de base de données utilisé pour stocker les informations sur les véhicules, clients et locations.
- MongoDB Shell (mongosh) : interface permettant d'exécuter des commandes MongoDB et de manipuler la base de données.
- Python : utilisé pour développer les scripts de génération et d'insertion des données dans la base.
- PyMongo : bibliothèque Python permettant la connexion et les échanges entre les scripts Python et MongoDB.

## Les instructions d'exécution

- 1 ouvrir MongoDB et démarrer MongoDB Compass
- 2 Installer les dépendances : pip install pymongo
- 3 Exécuter le script de peuplement de la base : python scripts/seed.py
- 4 Ouvrir mongo shell : mongosh
