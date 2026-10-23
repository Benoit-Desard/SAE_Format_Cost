# Form-Cost-O

Membres du groupe : Irvine YANG, Benoit DESARD, Esus CROUET, Evan FEVRIER, Yuki MARTIN

## Sujet 8: 

Le projet serait d'implémenter un site web permettant d'évaluer des couts des formations de l'IUT. En entrée, nous avons les fichiers des M3C de chaque formation qui contiennent des informations sur le nombre d'heures de cours TD TP et d'autonomie pour chaque année et chaque parcours de BUT. Il faudrait importer ces informations dans une base de données. A partir de cette base de données, en fonction du nombre de groupes de TD et de TP il faudrait calculer le coût en heures des formations de l'IUT. Par ailleurs, il serait intéressant d'avoir des indicateurs comme par exemple la charge de travail (répartition des heures de formations  au sein des semestres) ou le nombre total d'heures de formations suivi par les étudiants dans chacun des parcours...

## Objectif rendu première semaine 

Pour cette première semaine, à titre collectif d'une part, les livrables attendus sont les suivants :

    Documents de suivi de projet présentant la liste des taches à effectuer et la répartition des taches pour cette semaine
    Dossier de spécifications fonctionnelles (le "quoi")
        description générale du projet : typologie des acteurs et leurs rôles
        exigences fonctionnelles : fonctions principales attendues, diagrammes UML (use cases, séquences, activités), scénarios métiers (workflow, processus)
        règles de gestion : contraintes métier, validation, calcul
        interfaces et interactions : maquettes écrans, wireframes, interfaces autres (API, etc.)
        dictionnaire de données et MCD
        contraintes non fonctionnelles : performance (tps de réponse, tps d'exécution), sécurité (identification, authentification, preuve, droits), accessibilité

D'autre part, à titre individuel, nous vous demandons de rendre compte de votre activité professionnelle exercée tout au long de la vie du projet dans un rapport individuel. Autrement dit, il s'agit de démontrer quelles compétences ou quels apprentissages critiques ( voir document SAE 3.01a ) vous avez mis en œuvre lors de vos différentes actions. Cela devra s'appuyer sur des exemples concrets.

## Initialisation du projet

1. Créer l'environnement virtuel :

    ```bash
    virtualenv -p python3 venv
    ```
    ou
    ```bash
    python3 -m venv venv
    ```

2. Activer l'environnement virtuel :

    ```bash
    source venv/bin/activate
    ```

3. Installer les dépendances :

    ```bash
    pip install -r requirements.txt
    ```

4. Exporter les requirements dans un fichier requirements.txt :

    ```bash
    pip freeze > requirements.txt
    ```

## Lancement du projet

1. Lancer le serveur Flask :

    ```bash
    cd src && flask run
    ```

2. Aller sur la page de consultation (la seule fonctionnelle pour l'instant)

    Aller dans un navigateur et rentrer l'addresse `http://127.0.0.1:5000/consultation/`