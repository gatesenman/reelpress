# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

대규모 언어 모델로 짧은 영상을 만들고 Douyin, YouTube 같은 플랫폼에 게시합니다.

ReelPress는 Python 프로젝트입니다(`pyproject.toml`은 패키지 이름 `reelpress`, 버전 0.1.0을 선언). `reelpress` CLI 진입점과 웹 정적 자산을 제공합니다. 선택적 업로드 지원은 Playwright를 통해 사용할 수 있습니다.

## 스크린샷

이 저장소에는 아직 실제 제품 스크린샷이 없으며, 이 문서를 작성할 때 공식 UI 캡처도 확보할 수 없었습니다. 이 절은 자리가 표시일 뿐이며, 실제 화면이 생기면 추가하면 됩니다. 아이콘, 배지, 생성된 목업을 제품 스크린샷으로 보지 마세요.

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
