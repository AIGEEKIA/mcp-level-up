# MCP, server.py, Fonctions, Classes et Décorateurs – Résumé

## 1. Qu’est-ce qu’une classe, une fonction, une méthode ?
- **Classe** : Structure qui regroupe des données et des comportements (méthodes).
- **Fonction** : Bloc de code indépendant, utilisable partout.
- **Méthode** : Fonction définie à l’intérieur d’une classe.

## 2. Les décorateurs
- Un décorateur modifie ou enrichit le comportement d’une fonction ou méthode.
- Syntaxe : `@decorateur`
- MCP propose :
  - `@mcp.tool()` : Enregistre une fonction comme outil MCP
  - `@mcp.prompt()` : Enregistre une fonction comme prompt MCP
  - `@mcp.resource()` : Enregistre une fonction comme ressource MCP

## 3. Utilisation dans MCP
- On écrit une fonction Python classique.
- On l’enveloppe avec un décorateur MCP pour l’exposer au serveur.
- Exemple :
```python
@mcp.tool()
def addition(a: int, b: int) -> int:
    return a + b
```

## 4. Docstrings et documentation
- Les docstrings sont des commentaires multi-lignes juste sous la définition d’une classe ou d’une méthode.
- Elles expliquent le rôle, les paramètres et donnent des exemples.
- Exemple pour la classe FastMCP :
```python
class FastMCP(Generic[LifespanResultT]):
    """Ici se trouve la docstring de la classe FastMCP.
    Elle explique le rôle, les paramètres, et l’utilisation de la classe.
    """
    # ...
```
- Les méthodes comme `tool`, `prompt`, etc. ont des docstrings détaillées avec exemples.

## 5. Exécution d’un script Python dans un venv
- Pas besoin d’activer le venv dans le terminal : il suffit d’utiliser l’exécutable Python du venv.
- Exemple :
```bash
./venv/Scripts/python main.py  # Windows
./venv/bin/python main.py      # Linux/Mac
```

## 6. Bonnes pratiques
- Lire les docstrings dans le code source du framework pour comprendre l’utilisation.
- Utiliser les décorateurs MCP pour exposer ses fonctions au serveur et aux agents/LLM.
- Automatiser l’exécution des scripts avec le bon exécutable Python du venv.

---
Ce résumé regroupe toutes les connaissances clés sur MCP, les fonctions, les classes, les décorateurs et l’exécution dans un venv. Tu peux le compléter selon tes besoins !
