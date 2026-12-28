# tomorrowlab Webapp

NiceGUI 기반의 tomorrowlab 웹 서비스입니다.

## 구성

| 경로 | 설명 |
| --- | --- |
| `app/main.py` | 진입점. 페이지 등록, 정적 파일 마운트, `ui.run()` 호출 |
| `app/pages/` | `/`, `/about`, `/clock`, `/plot`, `/dataframe`, `/slideshow`, `/slots`, `/todos`, `/cards`, `/table`, `/chat` 페이지 |
| `app/toolbox/` | 계산기·유전자 변환 등 생명공학 도구 (`/toolbox/*`) |
| `app/theme.py`, `app/menu.py`, `app/style.py` | 공통 레이아웃, 사이드 메뉴, 스타일 |
| `app/api_router.py` | API 라우터 |
| `app/static/` | 이미지 등 정적 리소스 (`/static`) |
| `app/requirements.txt` | `uv export`로 생성된 pip 의존성 및 해시 |
| `pyproject.toml`, `uv.lock` | uv 프로젝트 정의 및 락 파일 |
| `Dockerfile`, `docker-compose.yml`, `.dockerignore` | 단일 이미지 빌드 및 로컬 Docker 실행 설정 |
| `enviroment.yml` | 레거시 conda 환경 명세 |

## 요구 사항

- Python 3.11 이상 (`.python-version`: `3.11`)
- [uv](https://docs.astral.sh/uv/) (의존성 관리)
- Docker / Docker Compose (컨테이너 실행 시)

## 실행

### 로컬 (uv)

```bash
uv sync
uv run python app/main.py
```

### Docker (단일 이미지 / Docker Compose)

```bash
docker build -t nicegui-tmmrlab .
docker run --rm -p 8080:8080 nicegui-tmmrlab
```

또는 로컬 개발 시:

```bash
docker compose up -d
```

기본 포트는 `8080`이며 `http://localhost:8080`에서 접속합니다. `docker-compose.yml`은 `./app`을 컨테이너의 `/app`에 마운트하므로 소스 수정이 즉시 반영됩니다.

```bash
docker compose ps
docker compose logs -f app
docker compose stop app
docker compose down
```

컨테이너의 `PUID`/`PGID` 및 `STORAGE_SECRET`은 `docker-compose.yml`의 `environment`에서 변경합니다.

## 의존성 관리

`pyproject.toml`을 수정한 뒤 락 파일과 pip requirements를 함께 갱신합니다.

```bash
uv lock
uv export --format requirements-txt --output-file app/requirements.txt
```

`pyproject.toml`의 `[tool.uv] override-dependencies`는 NiceGUI 전이 의존성의 최소 보안 버전을 고정하는 데 사용합니다.

`orjson`은 업스트림에 미해결 보안 취약점이 있어 `[tool.uv] exclude-dependencies = ["orjson"]`으로 의존성 트리에서 공식 배제합니다. `uv lock` / `uv export` / `uv pip install -r` 모두에 일관되게 적용되며, NiceGUI는 `orjson`이 없으면 표준 라이브러리 `json`을 사용하는 `nicegui.json.builtin_wrapper`로 자동 폴백합니다.

## Render 배포

`.github/workflows/deploy-render.yml`이 `main` 브랜치에 push될 때 Render Deploy Hook을 호출합니다.

Render 대시보드 → 서비스 → **Settings → Build & Deploy → Deploy Hook**에서 URL을 복사한 뒤,
GitHub 저장소 → **Settings → Secrets and variables → Actions**에 `RENDER_DEPLOY_HOOK_URL` 시크릿으로 등록하면 됩니다.

Render는 Docker Compose를 지원하지 않으므로, 저장소 루트의 **단일 `Dockerfile`**로 Web Service를 생성합니다.

- **Runtime**: Docker (Dockerfile Path: `Dockerfile`, 기본값)
- **Docker Command**: 비워둠 (`CMD ["python", "main.py"]` 사용)
- **Health Check Path**: `/` (선택)
- **포트**: `8080` (`PORT` 환경변수, `ui.run()` 기본값)

## 라이선스

[LICENSE](LICENSE) 참고.
