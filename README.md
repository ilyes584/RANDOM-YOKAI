# RANDOM-YOKAI

Prototype d'interface Windows pour un futur randomizer de **Yo-kai Watch 2 : Esprits Bouffis**.

## État du projet

Cette première version fournit :
- une interface sombre violette/noire ;
- les onglets Accueil, Randomizer, Paramètres, Mes ROMs, Historique, À propos, Nous contacter et Crédits ;
- la sélection locale d'un fichier `.3ds` ou `.cia` ;
- un historique de session.

**Le moteur qui modifie réellement les données du jeu n'est pas encore implémenté.** Le bouton de randomisation affiche donc un message indiquant que la fonction est en préparation.

## Prérequis

- Windows 10 ou 11
- Python 3.10 ou plus récent
- Tkinter (normalement inclus dans l'installation Windows de Python)

## Lancer depuis les sources

Dans le dossier du projet :

```powershell
python main.py
```

## Générer un exécutable Windows

```powershell
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --windowed --name RANDOM-YOKAI main.py
```

L'exécutable sera créé dans `dist/RANDOM-YOKAI.exe`.

## ROM et droits

L'application ne contient aucune ROM, clé, sauvegarde ou donnée extraite du jeu. Sélectionne uniquement une copie du jeu que tu es autorisé à utiliser. Ne partage pas de ROM protégée par le droit d'auteur.

## Développement à venir

- définir les formats et données de jeu pris en charge ;
- concevoir le moteur de randomisation ;
- ajouter validation, sauvegarde et restauration ;
- tester les fichiers générés avec un émulateur compatible.

## Avertissement

Projet de fan non officiel, sans affiliation avec LEVEL-5 ou Nintendo. Yo-kai Watch et ses éléments associés appartiennent à leurs ayants droit.
