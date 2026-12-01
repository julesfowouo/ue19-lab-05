# UE19 — Laboratoire 05

Cette application Python interroge JokeAPI avec la bibliothèque `requests`
et affiche une blague en français dans le terminal. Elle nécessite une
connexion à Internet.

## Lancer avec Python

Depuis le dossier du projet, avec Python 3 et un environnement virtuel activé :

```bash
python -m pip install -r requirements.txt
python app.py
```

## Lancer avec Docker

Depuis le dossier qui contient le `Dockerfile` :

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```
