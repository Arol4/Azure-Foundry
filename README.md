# Exemples Python pour Azure AI Foundry

Ce projet rassemble sept scripts indépendants pour analyser des images, générer un PNG et utiliser quatre outils de l’API Responses avec le SDK Python OpenAI sur Azure. Chaque exemple se lance depuis un terminal.

## Installation et connexion à Azure

Les commandes suivantes s’exécutent dans PowerShell, à la racine du projet. Le fichier `requirements.txt` fixe les versions des dépendances pour l’environnement utilisé par le projet (Python 3.15).

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
az login
```

La commande `az login` nécessite Azure CLI. Les scripts utilisent `DefaultAzureCredential` pour s’authentifier. En local, cette classe peut utiliser le compte connecté à Azure CLI. Ce compte doit avoir accès à la ressource Azure et aux déploiements utilisés.

Pour l’analyse d’images et les quatre exemples d’outils, renseignez l’URL de base de votre ressource dans un fichier `.env` à la racine. Remplacez la valeur d’exemple par votre URL Azure OpenAI v1.

```dotenv
RESOURCE_ENDPOINT_2652=https://<nom-de-ressource>.services.ai.azure.com/openai/v1/
```

Ces six scripts ciblent le déploiement `gpt-4.1-mini`. Si votre déploiement porte un autre nom, modifiez `deployment_name` dans le script à lancer. Il doit prendre en charge la fonctionnalité choisie.

## Analyser des images

Pour interroger une image locale, lancez le script depuis son dossier afin qu’il trouve les fichiers fournis.

```powershell
Push-Location '.\Images Analysis'
python .\local_image_client.py
Pop-Location
```

À la première invite, saisissez `tiger.jpg` ou `yugi.jpg`, puis posez une question, par exemple « Que fait le tigre sur cette photo ? ». Sur un système sensible à la casse, adaptez le chemin `./images/` dans le script pour qu’il corresponde au dossier `Images/`.

Pour obtenir une description en trois points de l’image en ligne, lancez la commande suivante depuis la racine. Vous pouvez changer l’URL dans la variable `image_url`.

```powershell
python '.\Images Analysis\online_image_client.py'
```

## Générer une image

Dans [generate_image.py](Images%20Generation/generate_image.py), renseignez directement votre URL Azure OpenAI v1 dans `endpoint` et le nom de votre déploiement d’images dans `deployment_name` (valeur fournie `gpt-image-1.5`). Modifiez `prompt` pour choisir le sujet.

```powershell
python '.\Images Generation\generate_image.py'
```

Avec la consigne fournie, le script génère un ourson polaire de 1024 × 1024 pixels. Il écrit `output.png` dans le dossier courant et remplace le fichier s’il existe déjà.

## Utiliser les outils de l’API Responses

Les trois commandes du tableau se lancent depuis la racine et affichent la réponse dans le terminal.

| Outil | Commande PowerShell | Exemple |
| --- | --- | --- |
| Recherche web | `python .\use-generative-ai-tools\chat_with_web_search.py` | Demande les actualités tech de la semaine. |
| Interpréteur de code | `python .\use-generative-ai-tools\chat_with_code_interpreter.py` | Demande à l’assistant de calculer la racine carrée de 16 avec Python. |
| Appel de fonction | `python .\use-generative-ai-tools\chat_with_fonction_tool.py` | Demandez « Quelle heure est-il ? » pour appeler la fonction locale `get_time`. Saisissez `quit` pour quitter. |

### Interroger le PDF de Camtech

Lancez ce quatrième exemple depuis le dossier qui contient `policies/`. Le script demande à l’assistant à quelle fréquence Camtech sauvegarde ses archives et combien de temps elle les conserve.

```powershell
Push-Location '.\use-generative-ai-tools\chat_with_file_search'
python .\chat_with_file_search.py
Pop-Location
```

À chaque exécution, le script crée un nouvel index vectoriel nommé `policy-docs` sur Azure et y téléverse [le PDF de politique de sauvegarde](use-generative-ai-tools/chat_with_file_search/policies/politique_sauvegarde_camtech.pdf). L’index et le fichier restent sur la ressource Azure après l’exécution.
