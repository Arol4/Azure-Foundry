# Exemples Python pour Azure AI Foundry

Ce dépôt propose sept exemples indépendants avec le SDK Python OpenAI sur Azure. Deux scripts analysent des images, un génère un fichier PNG et quatre illustrent les outils de l’API Responses.

## Installation et connexion à Azure

Le fichier `requirements.txt` fixe les versions des dépendances pour Python 3.15. Pour vous connecter en local avec `az login`, installez Azure CLI. Lancez les commandes suivantes dans PowerShell à la racine du projet.

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
az login
```

Les scripts s’authentifient avec `DefaultAzureCredential`, qui peut utiliser le compte connecté via `az login`. Ce compte doit avoir accès à la ressource Azure et au déploiement de l’exemple choisi.

## Configurer la ressource Azure

Les sept scripts lisent la même variable, `RESOURCE_ENDPOINT`. Créez un fichier `.env` à la racine du projet et indiquez l’URL de base Azure OpenAI v1 de votre ressource. Remplacez `<nom-ressource>` par son nom et conservez le suffixe `/openai/v1/`.

```dotenv
RESOURCE_ENDPOINT=https://<nom-ressource>.services.ai.azure.com/openai/v1/
```

| Exemples | Nom du déploiement par défaut |
| --- | --- |
| Analyse d’images et outils de l’API Responses | `gpt-4.1-mini` |
| Génération d’images | `gpt-image-1.5` |

Si vous utilisez plusieurs ressources, faites pointer `RESOURCE_ENDPOINT` vers celle qui héberge le déploiement voulu. Si son nom diffère de celui du tableau, modifiez `deployment_name` dans le script concerné. Le modèle déployé doit prendre en charge la fonctionnalité choisie.

## Analyser des images

### Image locale

Le script lit le fichier dans le sous-dossier `Images/` et envoie l’image à Azure avec votre question. Lancez ce bloc depuis la racine du projet.

```powershell
Push-Location '.\Images Analysis'
python .\local_image_client.py
Pop-Location
```

À la première invite, saisissez `tiger.jpg` ou `yugi.jpg`, puis posez une question, par exemple « Que fait le tigre sur cette photo ? ». Sur un système sensible à la casse, adaptez le chemin `./images/` dans le script pour qu’il corresponde au dossier `Images/`.

### Image en ligne

Pour obtenir une description en trois points, lancez la commande suivante depuis la racine. Pour analyser une autre image, modifiez `image_url` dans le script.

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

Le script crée le dossier `Output` dans le répertoire courant si nécessaire. Avec ces commandes, il écrit [Images Generation/Output/Bear.png](Images%20Generation/Output/Bear.png) et **remplace l’image existante**.

## Utiliser les outils de l’API Responses

Les trois commandes du tableau se lancent depuis la racine et affichent la réponse dans le terminal.

| Outil | Commande PowerShell | Comportement |
| --- | --- | --- |
| Recherche web | `python .\use-generative-ai-tools\chat_with_web_search.py` | Demande un résumé des actualités technologiques de la semaine. |
| Interpréteur de code | `python .\use-generative-ai-tools\chat_with_code_interpreter.py` | Force l’utilisation de Python pour calculer la racine carrée de 16. Affiche le code exécuté, puis le résultat (`4`). |
| Appel de fonction | `python .\use-generative-ai-tools\chat_with_fonction_tool.py` | Ouvre une conversation qui conserve l’historique jusqu’à la saisie de `quit`. |

Dans la conversation, demandez « Quelle heure est-il ? » pour tester `get_time`. Cette fonction renvoie la date et l’heure locales de la machine qui exécute le script.

### Interroger le PDF de Camtech

Le script utilise `file_search` pour demander à quelle fréquence Camtech sauvegarde ses archives et combien de temps elle les conserve. Lancez ce bloc depuis la racine du projet pour que le script trouve le dossier `policies/`.

```powershell
Push-Location '.\use-generative-ai-tools\chat_with_file_search'
python .\chat_with_file_search.py
Pop-Location
```

Le script réutilise le premier index vectoriel nommé `policy-docs` trouvé sur Azure ou le crée s’il n’existe pas. Il y téléverse [la politique de sauvegarde de Camtech](use-generative-ai-tools/chat_with_file_search/policies/politique_sauvegarde_camtech.pdf) uniquement si l’index ne contient aucun fichier nommé `politique_sauvegarde_camtech.pdf`. L’index et le fichier restent sur Azure après l’exécution.

**Si vous modifiez le PDF local**, le script continue d’interroger la copie déjà indexée sous ce nom. Il ne compare pas le contenu des fichiers.
