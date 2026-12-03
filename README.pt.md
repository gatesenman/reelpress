# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Gere vídeos curtos com grandes modelos de linguagem e publique-os em plataformas como o Douyin e o YouTube.

O ReelPress é um projeto Python (`pyproject.toml` declara o nome de pacote `reelpress`, versão 0.1.0). Inclui um ponto de entrada CLI `reelpress` e recursos web estáticos. O suporte opcional de carregamento está disponível através do Playwright.

## Capturas de ecrã

Este repositório ainda não inclui capturas de ecrã reais do produto, e não estava disponível nenhuma captura oficial da interface quando este documento foi escrito. Esta secção é um marcador de posição para quando existirem capturas reais. Não trate ícones, crachás ou maquetes geradas como capturas do produto.

## Funcionalidades

- Ponto de entrada da CLI `reelpress` e ativos estáticos Web.
- Suporte opcional de envio via Playwright (`pip install -e ".[upload]"`).

## Requisitos

Python 3.11+, FastAPI, Uvicorn e edge-tts. O Playwright é opcional.

## Instalação

O código está na raiz do repositório.

```bash
pip install -e .
reelpress --help
# Opcional: pip install -e ".[dev]" ou ".[upload]"
```

## Stack tecnológica

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Documentação

- [Licença](LICENSE)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este projeto é licenciado sob a licença MIT. Consulte o ficheiro [LICENSE](LICENSE) para mais pormenores.
