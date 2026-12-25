# Package espanso pour la traduction

[Une version anglaise de ce document est disponible ici.](https://github.com/ldenis-tech/espanso-hub/tree/translate-tools/packages/translate-tools/0.1.0/README.md)

Ce package utilise les logiciels [LocalTranslate](https://github.com/terslang/LocalTranslate) et [Crow Translate](https://apps.kde.org/crowtranslate/) pour fournir une interface homogène depuis espanso qui couvre différents besoins de traduction.

[LocalTranslate](https://github.com/terslang/LocalTranslate) utilise les [modèles de traduction neuronale de Firefox](https://github.com/mozilla/firefox-translations-models) pour effectuer des traductions localement sur votre appareil.

Avantages :

- traductions de haute qualité
- aucune connexion internet requise
- aucune donnée n'est transmise à un tiers

Inconvénients :

- l'installation prend de la place (~ 2,5 GiB)

[Crow Translate](https://apps.kde.org/crowtranslate/) utilise [Mozhi](https://codeberg.org/aryak/mozhi) pour s'interfacer avec plusieurs moteurs de traductions populaires. Il permet également de traduire du texte grâce à l'intelligence artificielle en utilisant n'importe quel point de terminaison local ou distant compatible OpenAI.

Avantages :

- grâce à [Mozhi](https://codeberg.org/aryak/mozhi), vous avez le choix parmi plusieurs moteurs de traductions (Google, Yandex, DeepL, Bing, LibreTranslate, MyMemory, Reverso). Vous pouvez aussi auto-héberger [Mozhi](https://codeberg.org/aryak/mozhi#installing) et [LibreTranslate](https://docs.libretranslate.com/#self-hosted) pour des traductions hors lignes et respectueuses de la vie privée
- traduisez avec l'intelligence artificielle en utilisant le service et le modèle de votre choix. Vous pouvez également utiliser [Ollama](https://ollama.com/download) et un modèle performant comme [translategemma](https://ollama.com/library/translategemma) pour des traductions hors lignes et respectueuses de la vie privée

Inconvénients :

- si vous voulez traduire avec l'intelligence artificielle localement il vous faudra une carte graphique suffisamment puissante pour avoir de bonnes performances

Ce package est disponible pour Linux uniquement.

## Installation

### xclip / wl-paste

Pour permettre au package de récupérer le texte du presse-papier, vous devez installer l'utilitaire `xclip` si vous utilisez X11 ou `wl-paste` si vous utilisez Wayland.

Sous Debian, `xclip` est distribué dans le paquet du même nom :

```bash
apt-get install xclip
```

et `wl-paste` est distribué dans le paquet `wl-clipboard` :

```bash
apt-get install wl-clipboard
```

### LocalTranslate

Notez que si vous n'avez pas l'intention d'utiliser les traductions locales avec [LocalTranslate](https://github.com/terslang/LocalTranslate), vous pouvez passer cette étape.

[LocalTranslate](https://github.com/terslang/LocalTranslate) est distribué comme flatpak et est disponible sur [Flathub](https://flathub.org/apps/dev.ters.LocalTranslate) :

```bash
flatpak install flathub dev.ters.LocalTranslate
```

### Crow Translate

Notez que si vous avez l'installation de n'utiliser que les traductions locales avec [LocalTranslate](https://github.com/terslang/LocalTranslate), vous n'êtes pas obligé d'installer [Crow Translate](https://apps.kde.org/crowtranslate/).

Si vous utilisez Debian forky ou supérieur (la version de [Crow Translate](https://apps.kde.org/crowtranslate/) dans le dépôt de trixie est obsolète), vous pouvez installer [Crow Translate](https://apps.kde.org/crowtranslate/) avec apt :

```bash
apt-get install crow-translate
```

Sinon, vous pouvez l'installer avec flatpak depuis [Flathub](https://flathub.org/en/apps/org.kde.CrowTranslate):

```bash
flatpak install flathub org.kde.CrowTranslate
```

## Configuration

### LocalTranslate

Aucune configuration n'est requise.

### Crow Translate

[Crow Translate](https://apps.kde.org/crowtranslate/) a besoin d'une instance [Mozhi](https://codeberg.org/aryak/mozhi) pour fonctionner. Au premier lancement de l'application, [Crow Translate](https://apps.kde.org/crowtranslate/) va chercher et enregistrer automatiquement l'instance publique la plus rapide. Vous pouvez changer l'instance utilisée en modifiant l'`URL` dans l'onglet `Mozhi` des paramètres de l'application.

Pour les traductions avec l'inteligence artificielle, il faut configurer le service de votre choix dans l'onglet `LocalAI` des paramètres de l'application.

## Activation des moteurs de traduction en ligne

> **Avertissement**
>
> Ce package envoie le contenu de votre presse-papier à des services en ligne pour en effectuer la traduction. Des informations sensibles (mot de passe par exemple) sont donc susceptibles d'être transmise en clair à un tiers. C'est pour cela que par défaut tous les moteurs de traduction en ligne sont désactivés. N'activez que les moteurs de traduction voulus.

Pour activer un moteur en ligne (Google, Yandex, Bing, DeepL, LibreTranslate, MyMemory, Reverso ou OpenAI), ouvrez le fichier `engines.yml` contenu dans ce package et mettez la variable correspondante à `yes`.

Notez que ces changements ne seront pas préservés lors d'une mise à jour du package. Vous devrez donc à nouveau activer les moteurs de traduction souhaités.

## Usage

### Depuis espanso

Ce package traduit le contenu du presse-papier avec le moteur de traduction, la langue source et la langue de destination du déclencheur utilisé.

Exemples de déclencheurs (pour traduire du français vers l'anglais) :

| Déclencheur    | Moteur de traduction |
| -------------- | -------------------- |
| :**l**t/fr/en/ | **L**ocalTranslate   |
| :**g**t/fr/en/ | **G**oogle           |
| :**y**t/fr/en/ | **Y**andex           |
| :**b**t/fr/en/ | **B**ing             |
| :**d**t/fr/en/ | **D**eepL            |
| :**i**t/fr/en/ | L**i**breTranslate   |
| :**m**t/fr/en/ | **M**yMemory         |
| :**r**t/fr/en/ | **R**everso          |
| :**o**t/fr/en/ | **O**penAI           |

Pour obtenir la liste des codes utilisables avec [LocalTranslate](https://github.com/terslang/LocalTranslate), utilisez cette commande :

```bash
flatpak run dev.ters.LocalTranslate --list-languages
```

Pour [Crow Translate](https://apps.kde.org/crowtranslate/), utilisez cette commande si vous avez installé l'application avec apt :

```bash
crow --codes
```

Ou celle-ci pour une installation avec flatpak :

```bash
flatpak run org.kde.CrowTranslate --codes
```

[Une démonstration à vitesse réelle est disponible ici.](https://nidimg.fr/7vs2v2ztt6.gif)

### Avec l'interface graphique

[LocalTranslate](https://github.com/terslang/LocalTranslate) et [Crow Translate](https://apps.kde.org/crowtranslate/) disposent tous les deux d'une interface graphique en plus de l'interface en ligne de commande.

## Résolution des problèmes

Si vous rencontrez ce message lorsque vous essayez d'effectuer une traduction :

```
[Espanso]: An error occurred during rendering, please examine the logs for more information.
```

Utilisez la commande ci-dessous pour inspecter les journaux :

```bash
espanso log
```

Si vous utilisez une instance publique de [Mozhi](https://codeberg.org/aryak/mozhi) et que vous voyez un message de ce type :

```
Error: Instance error: Instance error: request failed with status code: 429
```

C'est probablement que l'instance a été bloquée par les moteurs de traductions. Dans ce cas, la meilleure option, c'est d'héberger vous-même [Mozhi](https://codeberg.org/aryak/mozhi). Une image Docker est disponible pour une installation simplifiée : <https://codeberg.org/aryak/mozhi#installing>
