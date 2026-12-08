# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Générez de courtes vidéos avec de grands modèles de langage et publiez-les sur des plateformes telles que Douyin et YouTube.

ReelPress est un projet Python (`pyproject.toml` déclare le nom de paquet `reelpress`, version 0.1.0). Il fournit un point d'entrée CLI `reelpress` et des ressources web statiques. La prise en charge facultative du téléversement est disponible via Playwright.

## Captures d'écran

![Studio : sujet, texte lu, format d’image, voix et tâches récentes](docs/screenshots/01-studio.png)

*Studio : sujet, texte lu, format d’image, voix et tâches récentes*

![Comptes de publication : YouTube, Douyin, Kuaishou, Xiaohongshu et Bilibili](docs/screenshots/02-accounts.png)

*Comptes de publication : YouTube, Douyin, Kuaishou, Xiaohongshu et Bilibili*

![Paramètres : clés du modèle, fournisseurs de médias et API YouTube](docs/screenshots/03-settings.png)

*Paramètres : clés du modèle, fournisseurs de médias et API YouTube*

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

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/reelpress/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/reelpress/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

