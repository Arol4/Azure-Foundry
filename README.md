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

Dans un fichier `.env` à la racine du projet, renseignez l’URL de base Azure OpenAI v1 de la ressource qui héberge chaque déploiement. Vous pouvez renseigner uniquement la variable de l’exemple que vous lancez.

```dotenv
# Analyse d’images et outils de l’API Responses
RESOURCE_ENDPOINT_2652=https://<ressource-analyse-et-outils>.services.ai.azure.com/openai/v1/

# Génération d’images
RESOURCE_ENDPOINT_6817=https://<ressource-generation>.services.ai.azure.com/openai/v1/
```

Les scripts d’analyse et d’outils ciblent le déploiement `gpt-4.1-mini`. Le script de génération cible `gpt-image-1.5`. Si votre déploiement porte un autre nom, modifiez `deployment_name` dans le script à lancer. Il doit prendre en charge la fonctionnalité choisie.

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

La consigne par défaut génère une image de 1024 × 1024 pixels représentant un ourson polaire. Pour changer de sujet, modifiez l’argument `prompt` dans [generate_image.py](Images%20Generation/generate_image.py).

```powershell
Push-Location '.\Images Generation'
python .\generate_image.py
Pop-Location
```

Le script crée le dossier `Output` dans le répertoire courant. Avec les commandes ci-dessus, il écrit `Images Generation/Output/Bear.png` et remplace ce fichier s’il existe déjà.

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
