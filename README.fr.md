# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Générez de courtes vidéos avec de grands modèles de langage et publiez-les sur des plateformes telles que Douyin et YouTube.

ReelPress est un projet Python (`pyproject.toml` déclare le nom de paquet `reelpress`, version 0.1.0). Il fournit un point d'entrée CLI `reelpress` et des ressources web statiques. La prise en charge facultative du téléversement est disponible via Playwright.

## Captures d'écran

Ce dépôt ne contient pas encore de captures d'écran réelles du produit, et aucune capture officielle de l'interface n'était disponible lors de la rédaction. Cette section est un espace réservé, à compléter lorsque des captures existeront. N'utilisez pas des icônes, badges ou maquettes générées comme captures du produit.

## Fonctionnalités

- Point d'entrée CLI `reelpress` et actifs statiques Web.
- Prise en charge facultative du téléversement via Playwright (`pip install -e ".[upload]"`).

## Prérequis

Python 3.11+, FastAPI, Uvicorn et edge-tts. Playwright est facultatif.

## Installation

Les sources sont à la racine du dépôt.

```bash
pip install -e .
reelpress --help
# Facultatif : pip install -e ".[dev]" ou ".[upload]"
```

## Pile technique

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Documentation

- [Licence](LICENSE)

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce projet est placé sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour les détails.
