# Espanso package for translation

[A french version of this document is available here.](https://github.com/ldenis-tech/espanso-hub/tree/translate-tools/packages/translate-tools/0.1.0/README.fr.md)

This package uses the [LocalTranslate](https://github.com/terslang/LocalTranslate) and [Crow Translate](https://apps.kde.org/crowtranslate/) software to provide a unified interface from Espanso that covers different translation needs.

[LocalTranslate](https://github.com/terslang/LocalTranslate) uses the [Firefox neural translation models](https://github.com/mozilla/firefox-translations-models) to perform translations locally on your device.

Advantages:

- High-quality translations
- No internet connection required
- No data is transmitted to a third party

Disadvantages:

- Installation takes up space (~2.5 GiB)

[Crow Translate](https://apps.kde.org/crowtranslate/) uses [Mozhi](https://codeberg.org/aryak/mozhi) to interface with several popular translation engines. It also allows you to translate text using artificial intelligence by using any compatible local or remote OpenAI endpoint.

Advantages:

- Thanks to [Mozhi](https://codeberg.org/aryak/mozhi), you have a choice of several translation engines (Google, Yandex, DeepL, Bing, LibreTranslate, MyMemory, Reverso). You can also self-host [Mozhi](https://codeberg.org/aryak/mozhi#installing) and [LibreTranslate](https://docs.libretranslate.com/#self-hosted) for offline and privacy-respecting translations.
- Translate using artificial intelligence by using the service and model of your choice. You can also use [Ollama](https://ollama.com/download) and a powerful model like [translategemma](https://ollama.com/library/translategemma) for offline and privacy-respecting translations.

Disadvantages:

- If you want to translate using artificial intelligence locally, you will need a sufficiently powerful graphics card to achieve good performance.

This package is available for Linux only.

## Installation

### xclip / wl-paste

To enable the package to retrieve text from the clipboard, you need to install the `xclip` utility if you are using X11 or `wl-paste` if you are using Wayland.

On Debian, `xclip` is distributed in a package of the same name:

```bash
apt-get install xclip
```

and `wl-paste` is distributed in the `wl-clipboard` package:

```bash
apt-get install wl-clipboard
```

### LocalTranslate

Please note that if you don't intend to use local translations with [LocalTranslate](https://github.com/terslang/LocalTranslate), you can skip this step.

[LocalTranslate](https://github.com/terslang/LocalTranslate) is distributed as a Flatpak and is available on [Flathub](https://flathub.org/apps/dev.ters.LocalTranslate):

```bash
flatpak install flathub dev.ters.LocalTranslate
```

### Crow Translate

Please note that if you only plan to use local translations with [LocalTranslate](https://github.com/terslang/LocalTranslate), you are not required to install [Crow Translate](https://apps.kde.org/crowtranslate/).

If you are using Debian Forky or later (the version of [Crow Translate](https://apps.kde.org/crowtranslate/) in the Trixie repository is outdated), you can install [Crow Translate](https://apps.kde.org/crowtranslate/) with apt:

```bash
apt-get install crow-translate
```

Otherwise, you can install it with Flatpak from [Flathub](https://flathub.org/en/apps/org.kde.CrowTranslate):

```bash
flatpak install flathub org.kde.CrowTranslate
```

## Configuration

### LocalTranslate

No configuration is required.

### Crow Translate

[Crow Translate](https://apps.kde.org/crowtranslate/) requires an instance of [Mozhi](https://codeberg.org/aryak/mozhi) to function. Upon the first launch of the application, [Crow Translate](https://apps.kde.org/crowtranslate/) will automatically search for and register the fastest available public instance. You can change the instance used by modifying the `URL` in the `Mozhi` tab of the application settings.

For translations using artificial intelligence, you need to configure the service of your choice in the `LocalAI` tab of the application settings.

## Activating online translation engines

> **Warning**
>
> This package sends the content of your clipboard to online services for translation. Sensitive information (such as passwords) may therefore be transmitted in plain text to a third party. For this reason, all online translation engines are disabled by default. Only activate the translation engines you want to use.

To activate an online engine (Google, Yandex, Bing, DeepL, LibreTranslate, MyMemory, Reverso, or OpenAI), open the `engines.yml` file contained in this package and set the corresponding variable to `yes`.

Please note that these changes will not be preserved during a package update. You will therefore need to reactivate the desired translation engines.

## Usage

### From Espanso

This package translates the clipboard content using the translation engine, source language, and target language of the trigger used.

Examples of triggers (to translate from French to English):

| Trigger        | Translation Engine   |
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

To get the list of codes usable with [LocalTranslate](https://github.com/terslang/LocalTranslate), use this command:

```bash
flatpak run dev.ters.LocalTranslate --list-languages
```

For [Crow Translate](https://apps.kde.org/crowtranslate/), use this command if you installed the application with apt:

```bash
crow --codes
```

Or this one for a flatpak installation:

```bash
flatpak run org.kde.CrowTranslate --codes
```

[A real-time demonstration is available here.](https://nidimg.fr/7vs2v2ztt6.gif)

### With the Graphical Interface

Both [LocalTranslate](https://github.com/terslang/LocalTranslate) and [Crow Translate](https://apps.kde.org/crowtranslate/) have a graphical interface in addition to the command-line interface.

## Troubleshooting

If you encounter this message when trying to perform a translation:

```
[Espanso]: An error occurred during rendering, please examine the logs for more information.
```

Use the command below to inspect the logs:

```bash
espanso log
```

If you are using a public instance of [Mozhi](https://codeberg.org/aryak/mozhi) and you see a message like this:

```
Error: Instance error: Instance error: request failed with status code: 429
```

It is likely that the instance has been blocked by the translation engines. In this case, the best option is to host [Mozhi](https://codeberg.org/aryak/mozhi) yourself. A Docker image is available for simplified installation: <https://codeberg.org/aryak/mozhi#installing>
