# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

대규모 언어 모델로 짧은 영상을 만들고 Douyin, YouTube 같은 플랫폼에 게시합니다.

ReelPress는 Python 프로젝트입니다(`pyproject.toml`은 패키지 이름 `reelpress`, 버전 0.1.0을 선언). `reelpress` CLI 진입점과 웹 정적 자산을 제공합니다. 선택적 업로드 지원은 Playwright를 통해 사용할 수 있습니다.

## 스크린샷

![작업대: 주제, 내레이션, 화면 비율, 음성 및 최근 작업](docs/screenshots/01-studio.png)

*작업대: 주제, 내레이션, 화면 비율, 음성 및 최근 작업*

![게시 계정: YouTube, 더우인, 콰이쇼우, 샤오홍슈, 빌리빌리](docs/screenshots/02-accounts.png)

*게시 계정: YouTube, 더우인, 콰이쇼우, 샤오홍슈, 빌리빌리*

![설정: 모델 키, 소재 제공자 및 YouTube API](docs/screenshots/03-settings.png)

*설정: 모델 키, 소재 제공자 및 YouTube API*

## 기능

- CLI 진입점 `reelpress`와 웹 정적 자산.
- Playwright를 통한 선택적 업로드 지원(`pip install -e ".[upload]"`).

## 요구 사항

Python 3.11+, FastAPI, Uvicorn, edge-tts. Playwright는 선택입니다.

## 설치

소스는 저장소 루트에 있습니다.

```bash
pip install -e .
reelpress --help
# 선택: pip install -e ".[dev]" 또는 ".[upload]"
```

## 기술 스택

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## 관련 문서

- [라이선스](LICENSE)

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 프로젝트는 MIT 라이선스입니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참고하세요.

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

