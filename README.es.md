# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Genere vídeos cortos con modelos de lenguaje grandes y publíquelos en plataformas como Douyin y YouTube.

ReelPress es un proyecto Python (`pyproject.toml` declara el nombre de paquete `reelpress`, versión 0.1.0). Incluye un punto de entrada CLI `reelpress` y recursos estáticos web. El soporte de carga opcional está disponible a través de Playwright.

## Capturas de pantalla

Este repositorio aún no incluye capturas reales del producto, y no hubo una captura oficial de la interfaz al redactar este documento. Esta sección es un marcador de posición para cuando existan capturas reales. No trate iconos, insignias ni maquetas generadas como capturas del producto.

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
