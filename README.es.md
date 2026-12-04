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
