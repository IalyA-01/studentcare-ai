# Cahier des charges — StudentCare AI

**Projet :** Développement et déploiement d'une application d'intelligence artificielle pour l'analyse et la classification des difficultés étudiantes.

**Version :** 1.0  
**Type de projet :** Intelligence artificielle, Machine Learning, MLOps et DevOps  
**Équipe :** 4 membres  
**Environnement cible :** Linux (CachyOS) et Windows  
**Date de livraison :** 30 décembre 2026

---

# 1. Présentation du projet

## 1.1. Contexte

Les étudiants rencontrent régulièrement différentes difficultés au cours de leur parcours universitaire. Celles-ci peuvent être d'ordre académique, financier, administratif ou personnel.

L'identification rapide de ces difficultés permettrait de mieux orienter les étudiants vers les services et les ressources susceptibles de les accompagner.

Dans ce contexte, StudentCare AI est une application reposant sur un modèle d'intelligence artificielle pré-entraîné permettant d'analyser des descriptions textuelles de situations étudiantes et de les classer automatiquement selon leur catégorie.

Le projet met également l'accent sur l'intégration d'un modèle existant dans une application logicielle, ainsi que sur l'automatisation des processus de test, de conteneurisation et de déploiement à travers une chaîne CI/CD.

## 1.2. Problématique

Comment exploiter un modèle d'intelligence artificielle pré-entraîné afin d'automatiser l'identification et la classification des difficultés rencontrées par les étudiants, tout en assurant la fiabilité, la portabilité et la facilité de déploiement de l'application ?

## 1.3. Objectif général

Concevoir, développer et déployer une application intelligente capable d'analyser des descriptions textuelles de situations étudiantes et d'identifier automatiquement la catégorie de difficulté correspondante, en s'appuyant sur un modèle pré-entraîné exécuté localement.

## 1.4. Objectifs spécifiques

- Intégrer un modèle de classification Zero-Shot pré-entraîné.
- Permettre l'analyse de textes rédigés en français.
- Classifier les difficultés étudiantes selon des catégories prédéfinies.
- Exposer les fonctionnalités du modèle à travers une API REST.
- Automatiser les tests et les vérifications du code.
- Conteneuriser l'application avec Docker.
- Mettre en place une chaîne d'intégration et de déploiement continus.
- Déployer l'application sur une infrastructure accessible à distance.

---

# 2. Périmètre fonctionnel

## 2.1. Fonctionnalités principales

### F01 — Saisie d'une description

L'application doit permettre à un utilisateur de soumettre une description textuelle exposant une difficulté rencontrée par un étudiant.

Exemple :

> Je rencontre des difficultés en programmation. Mes résultats sont faibles et je n'arrive plus à suivre certains cours.

### F02 — Analyse du texte

Le système doit transmettre le texte au modèle d'intelligence artificielle pré-entraîné afin d'effectuer une classification Zero-Shot.

Le modèle devra comparer le texte soumis à un ensemble de catégories prédéfinies.

### F03 — Classification des difficultés

Les catégories retenues sont :

1. Difficultés académiques.
2. Difficultés financières.
3. Stress et motivation.
4. Problèmes administratifs.
5. Orientation universitaire.

### F04 — Présentation des résultats

L'application doit retourner :

- La catégorie prédite.
- Le score associé à chaque catégorie.
- La catégorie ayant obtenu le score le plus élevé.
- Une réponse structurée au format JSON.

Les scores représentent les résultats de classement du modèle et ne doivent pas être interprétés comme des probabilités médicales ou des probabilités calibrées.

### F05 — Vérification de disponibilité

L'application doit exposer un endpoint permettant de vérifier son état de fonctionnement.

### F06 — Documentation interactive

L'API doit disposer d'une documentation interactive permettant de tester les endpoints sans développer une interface graphique supplémentaire.

---

# 3. Technologies et outils

| Domaine | Technologie | Rôle |
|---|---|---|
| Langage | Python 3.11 | Développement |
| Modèle IA | Multilingual MiniLMv2-L6 | Classification Zero-Shot |
| Framework IA | Hugging Face Transformers | Chargement et exploitation du modèle |
| Backend IA | PyTorch | Exécution du modèle |
| API REST | FastAPI | Exposition des fonctionnalités |
| Validation | Pydantic | Validation des requêtes |
| Tests | Pytest | Tests automatisés |
| Conteneurisation | Docker | Isolation de l'environnement |
| Orchestration locale | Docker Compose | Démarrage de l'application |
| Gestion de versions | Git / GitHub | Collaboration |
| CI/CD | GitHub Actions | Automatisation des tests et du déploiement |
| Hébergement | Render | Déploiement de l'application |

## 3.1. Modèle d'intelligence artificielle

Le projet utilisera le modèle pré-entraîné :

`MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli`

Ce modèle est destiné aux tâches de classification Zero-Shot multilingue.

Il permettra d'effectuer des classifications sans procéder à un nouvel entraînement sur un dataset spécifique au projet.

Le modèle sera téléchargé une première fois, puis sauvegardé localement afin de permettre son exploitation sans dépendance à un service externe d'inférence.

**Aucune phase d'entraînement d'un nouveau modèle n'est prévue dans le périmètre du projet.**

---

# 4. Architecture technique

## 4.1. Architecture générale

```text
                   UTILISATEUR
                        |
                        v
                 REQUÊTE HTTP
                        |
                        v
                +---------------+
                |    FastAPI    |
                +---------------+
                        |
                        v
                +---------------+
                |  Validation   |
                |   Pydantic    |
                +---------------+
                        |
                        v
                +---------------+
                | Modèle IA     |
                | MiniLMv2-L6   |
                | Local         |
                +---------------+
                        |
                        v
                +---------------+
                | Classification|
                | Zero-Shot     |
                +---------------+
                        |
                        v
                +---------------+
                | Réponse JSON  |
                +---------------+
```

## 4.2. Architecture CI/CD

```text
       Développeur
            |
            v
       Git Push
            |
            v
       GitHub Repository
            |
            v
       GitHub Actions
            |
            v
     Tests automatisés
            |
            v
      Build Docker
            |
            v
    Validation du build
            |
            v
      Déploiement
         Render
            |
            v
     Application en ligne
```

## 4.3. Organisation des fichiers

Le dépôt GitHub devra respecter l'organisation suivante :

```text
studentcare-ai/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── classifier.py
│
├── models/
│   └── studentcare-model/
│
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_classifier.py
│
├── scripts/
│   └── download_model.py
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile
├── requirements.txt
└── README.md
```

Les fichiers de poids du modèle ne seront pas nécessairement versionnés dans Git. Leur distribution sera gérée séparément afin d'éviter d'alourdir le dépôt.

---

# 5. Spécifications techniques

## 5.1. API REST

L'application devra exposer les endpoints suivants :

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/` | Présentation de l'application |
| GET | `/health` | Vérification de disponibilité |
| POST | `/predict` | Classification d'une difficulté étudiante |

### Exemple de requête POST /predict

```json
{
  "message": "Je rencontre des difficultés en programmation et mes résultats sont faibles."
}
```

### Exemple de réponse

```json
{
  "category": "difficultés académiques",
  "score": 0.85,
  "all_results": [
    {
      "category": "difficultés académiques",
      "score": 0.85
    },
    {
      "category": "stress et motivation",
      "score": 0.08
    },
    {
      "category": "difficultés financières",
      "score": 0.03
    }
  ]
}
```

*Les valeurs ci-dessus sont données à titre illustratif.*

## 5.2. Gestion du modèle

Le chargement du modèle devra être effectué une seule fois au démarrage de l'application.

Les prédictions devront être réalisées localement à partir des fichiers préalablement téléchargés.

L'application devra pouvoir fonctionner avec les variables d'environnement suivantes :

```env
MODEL_PATH=./models/studentcare-model
TRANSFORMERS_OFFLINE=1
HF_HUB_OFFLINE=1
```

Le téléchargement initial du modèle sera réalisé à l'aide d'un script dédié.

## 5.3. Gestion des erreurs

L'application devra gérer les situations suivantes :

- Texte vide ou invalide.
- Texte dépassant la longueur maximale autorisée.
- Modèle indisponible ou fichiers manquants.
- Erreur lors de l'inférence.
- Requête HTTP malformée.

Les erreurs devront être retournées sous une forme structurée.

---

# 6. Exigences non fonctionnelles

## 6.1. Portabilité

L'application devra fonctionner sur :

- Linux, notamment CachyOS.
- Windows 10/11 avec Docker Desktop et WSL2.

Les environnements de développement devront utiliser une configuration commune définie dans Docker.

## 6.2. Performance

- Le modèle devra être chargé une seule fois au démarrage.
- Les prédictions devront être réalisées sans appel à une API externe d'intelligence artificielle.
- L'application devra fonctionner sur CPU.
- L'utilisation du GPU restera facultative.

## 6.3. Maintenabilité

- Le code devra être organisé en modules indépendants.
- Les dépendances devront être centralisées dans `requirements.txt`.
- Les modifications devront être suivies avec Git.
- Les fonctions principales devront être documentées.

## 6.4. Sécurité

- Les secrets et tokens ne devront jamais être versionnés.
- Les variables sensibles devront être configurées dans l'environnement d'exécution.
- Les entrées utilisateur devront être validées.
- Les erreurs ne devront pas exposer d'informations sensibles.

## 6.5. Confidentialité

Les descriptions soumises devront être traitées sans conservation inutile de données personnelles.

L'application ne devra pas prétendre établir un diagnostic psychologique ou financier. Les résultats seront uniquement des indications destinées à faciliter l'orientation de l'étudiant.

---

# 7. Mise en place du CI/CD

## 7.1. Intégration continue (CI)

À chaque push ou pull request sur le dépôt GitHub, GitHub Actions devra :

1. Récupérer le code source.
2. Installer Python et les dépendances.
3. Exécuter les tests Pytest.
4. Vérifier que l'application peut être importée.
5. Construire l'image Docker si les vérifications précédentes réussissent.

Les tests unitaires du classificateur pourront utiliser des réponses simulées afin d'éviter le téléchargement du modèle à chaque exécution du pipeline.

Un test d'intégration distinct devra vérifier le fonctionnement réel du modèle.

## 7.2. Déploiement continu (CD)

Après validation des modifications sur la branche principale :

1. Construire une image Docker.
2. Déclencher le déploiement sur Render.
3. Vérifier que l'application démarre correctement.
4. Vérifier la disponibilité de l'API.

Les poids du modèle devront être accessibles à l'environnement de production.

Le déploiement ne devra pas dépendre du cache local d'une machine de développement.

---

# 8. Organisation de l'équipe

Le projet sera réalisé par une équipe de quatre membres.

| Membre | Responsabilités | Livrables |
|---|---|---|
| Membre 1 | Intégration du modèle IA et gestion des fichiers du modèle | `classifier.py`, script de téléchargement |
| Membre 2 | Développement de l'API et validation des données | `main.py`, `schemas.py` |
| Membre 3 | Tests automatisés et CI/CD | Tests Pytest, workflow GitHub Actions |
| Membre 4 | Docker, déploiement et documentation | Dockerfile, Compose, README, configuration de déploiement |

Chaque membre devra travailler sur une branche dédiée avant intégration dans la branche principale.

Le responsable de l'intégration veillera à la cohérence des interfaces entre les différents modules.

---

# 9. Planning prévisionnel

Compte tenu du délai de réalisation, le planning sera organisé sur deux jours.

## Jour 1 : Développement et intégration

| Période | Tâches |
|---|---|
| Matin | Initialisation du dépôt et téléchargement du modèle |
| Matin | Test de l'inférence locale |
| Après-midi | Développement de l'API |
| Après-midi | Création des tests |
| Fin de journée | Intégration des modules |
| Soir | Conteneurisation et tests locaux |

## Jour 2 : Automatisation et livraison

| Période | Tâches |
|---|---|
| Matin | Configuration de GitHub Actions |
| Matin | Validation du pipeline CI |
| Après-midi | Déploiement sur Render |
| Après-midi | Tests de l'application déployée |
| Fin de journée | Documentation et captures d'écran |
| Fin de journée | Préparation de la démonstration |

---

# 10. Livrables attendus

À la fin du projet, les éléments suivants devront être disponibles :

1. **Code source complet :** dépôt GitHub contenant l'application.
2. **Modèle pré-entraîné :** fichiers nécessaires à son exécution locale.
3. **API REST :** endpoints fonctionnels et documentés.
4. **Tests automatisés :** suite de tests Pytest.
5. **Docker :** Dockerfile et fichier Docker Compose.
6. **Pipeline CI/CD :** workflow GitHub Actions fonctionnel.
7. **Déploiement :** URL publique de l'application, sous réserve de disponibilité de l'hébergement.
8. **Documentation :** README expliquant l'installation, l'utilisation et l'architecture.
9. **Rapport de projet :** présentation des choix techniques, des étapes de réalisation et des résultats.

---

# 11. Critères de validation et de recette

Le projet sera considéré comme fonctionnel lorsque les critères suivants seront satisfaits.

| ID | Critère | Résultat attendu |
|---|---|---|
| C01 | Chargement du modèle | Modèle chargé depuis le stockage local |
| C02 | Classification | Une description est classée dans les catégories prévues |
| C03 | API | L'endpoint `/predict` retourne une réponse JSON valide |
| C04 | Validation | Les entrées invalides sont rejetées correctement |
| C05 | Tests | Les tests automatisés passent |
| C06 | Docker | L'application démarre dans un conteneur |
| C07 | Portabilité | L'application fonctionne sur Linux et Windows via Docker |
| C08 | CI/CD | Le workflow GitHub Actions s'exécute correctement |
| C09 | Déploiement | L'application est accessible depuis une URL publique |
| C10 | Inférence locale | Aucune API externe d'IA n'est sollicitée pendant les prédictions |

---

# 12. Limites et perspectives d'évolution

## 12.1. Limites du projet

- Les performances dépendent de la qualité du modèle pré-entraîné.
- Les catégories sont définies à l'avance.
- Le système ne possède pas de connaissances spécifiques sur chaque établissement universitaire.
- Les scores de classification ne constituent pas des probabilités calibrées.
- Le système ne remplace pas l'intervention d'un conseiller ou d'un professionnel compétent.
- Le fonctionnement hors ligne nécessite que les fichiers du modèle soient préalablement disponibles.

## 12.2. Perspectives d'évolution

Des améliorations pourront être envisagées ultérieurement :

- Création d'une interface utilisateur dédiée.
- Ajout d'un historique des classifications avec consentement.
- Personnalisation des catégories selon les établissements.
- Ajout d'un module de recommandations.
- Mise en place d'un système de monitoring.
- Évaluation comparative de plusieurs modèles pré-entraînés.
- Ajout d'un mécanisme de retour utilisateur pour améliorer la qualité des classifications.

---

# 13. Conclusion

StudentCare AI a pour ambition de démontrer comment un modèle d'intelligence artificielle pré-entraîné peut être intégré dans une application logicielle complète et exploitable.

Au-delà de la classification automatique des difficultés étudiantes, le projet met en évidence l'importance des pratiques modernes de développement logiciel et de déploiement.

L'utilisation de FastAPI, Docker et GitHub Actions permettra de mettre en place un processus reproductible, portable et automatisé, depuis le développement jusqu'à la mise en production.

Le projet constituera ainsi une démonstration pratique de l'intégration de l'intelligence artificielle dans un environnement DevOps, sans nécessiter la création ou l'entraînement d'un nouveau modèle.
