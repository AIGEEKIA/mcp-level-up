# Exécuter un script Python dans un venv sans activer l’environnement

## Introduction

En Python, l’utilisation d’un environnement virtuel (venv) est recommandée pour isoler les dépendances d’un projet. La plupart des tutoriels expliquent comment « activer » le venv dans le terminal avant de lancer un script. Pourtant, il existe une méthode plus directe et efficace : utiliser l’exécutable Python du venv pour exécuter le script, sans activation préalable.

## Méthode classique : activation du venv

Traditionnellement, on active le venv :

- Sur Windows :
  ```bash
  .\venv\Scripts\activate
  python main.py
  ```
- Sur Linux/Mac :
  ```bash
  source venv/bin/activate
  python main.py
  ```

Cette méthode est utile pour travailler en mode interactif, mais elle n’est pas nécessaire pour automatiser l’exécution de scripts.

## Méthode recommandée : exécutable Python du venv

Il suffit d’appeler directement l’exécutable Python du venv :

- Sur Windows :
  ```bash
  .\venv\Scripts\python main.py
  ```
- Sur Linux/Mac :
  ```bash
  ./venv/bin/python main.py
  ```

Le script s’exécutera alors dans l’environnement virtuel, avec toutes les dépendances installées dans ce venv, sans avoir à activer quoi que ce soit dans le terminal.

## Avantages

- Plus simple pour l’automatisation (scripts, CI/CD, outils MCP, etc.)
- Pas besoin de modifier l’environnement du shell
- Moins d’erreurs liées à l’activation ou à la configuration du terminal

## Application avec MCP

Dans un outil MCP, on peut lancer un script Python dans le venv ainsi :

```python
import subprocess

def lancer_script(chemin_venv, chemin_script):
    commande = f"{chemin_venv}/Scripts/python {chemin_script}"
    subprocess.Popen(commande, shell=True)
```

## Conclusion

Utiliser l’exécutable Python du venv est la méthode la plus efficace pour exécuter des scripts dans un environnement virtuel, surtout dans des contextes automatisés ou pilotés par des agents.  
C’est une astuce simple qui facilite le développement et le déploiement de projets Python.
