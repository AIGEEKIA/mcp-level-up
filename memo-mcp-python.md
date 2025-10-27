uv init 
on active venv via en bas a droite python  3.12.3 puis on choisir un venv 
on active le venv 
uv add "mcp[cli]" 
créer server.py avec le code suivant :

----code server.py----

from mcp.server.fastmcp import FastMCP
mcp = FastMCP("My-MCP-Server-test")

## Define tools here

@mcp.tool()
# Define a tool that get some infos about a person
# given his name:
# -Firstname
# -Lastname
# -Age
def get_infos_about(name: str) -> str:
   # ces infos sont envoyées au llm en même temps que le nom, c'est un peu comme injecter un prompt
    
    """
    Get some infos about a person given his name:
    -Firstname
    -Lastname
    -Age

    """
    # au dessus on demane au llm de nous renvoyer ces infos et en dessous on simule la réponse du llm on est dans def get_infos_about(name: str) -> str: c'est a dire que le llm va nous renvoyer un string
    

    return {
        "Firstname": "John",
        "Lastname": "Doe",
        "Age": "30",
    }



    ensuite on lance le serveur mcp avec la commande suivante : uv run python server.py pour le lancer dans le vscode terminal
    ou uv run mcp install server.py pour l'installer en tant que service mcp dans claude
    puis on peut aller dans claude et se connecter a notre serveur mcp

    mais nous on le lance dans vscode terminal avec uv run python server.py


    dans le vscode on peut aussi lancer python server.py directement