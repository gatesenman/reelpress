# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Genere vídeos cortos con modelos de lenguaje grandes y publíquelos en plataformas como Douyin y YouTube.

ReelPress es un proyecto Python (`pyproject.toml` declara el nombre de paquete `reelpress`, versión 0.1.0). Incluye un punto de entrada CLI `reelpress` y recursos estáticos web. El soporte de carga opcional está disponible a través de Playwright.

## Capturas de pantalla

![Estudio: tema, guion, relación de aspecto, voz y trabajos recientes](docs/screenshots/01-studio.png)

*Estudio: tema, guion, relación de aspecto, voz y trabajos recientes*

![Cuentas de publicación: YouTube, Douyin, Kuaishou, Xiaohongshu y Bilibili](docs/screenshots/02-accounts.png)

*Cuentas de publicación: YouTube, Douyin, Kuaishou, Xiaohongshu y Bilibili*

![Ajustes: claves del modelo, proveedores de material y API de YouTube](docs/screenshots/03-settings.png)

*Ajustes: claves del modelo, proveedores de material y API de YouTube*

## Funciones

- Punto de entrada de la CLI `reelpress` y activos estáticos web.
- Soporte opcional de carga mediante Playwright (`pip install -e ".[upload]"`).

## Requisitos

Python 3.11+, FastAPI, Uvicorn y edge-tts. Playwright es opcional.

## Instalación

El código está en la raíz del repositorio.

```bash
pip install -e .
reelpress --help
# Opcional: pip install -e ".[dev]" o ".[upload]"
```

## Stack tecnológico

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Documentación

- [Licencia](LICENSE)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este proyecto se publica bajo la licencia MIT. Consulte el archivo [LICENSE](LICENSE) para más detalles.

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

