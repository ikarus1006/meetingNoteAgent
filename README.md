# AI Note Agent (Meeting Note Agent)

회의 음성을 실시간 기록하고 Confluence에 구조화된 회의록을 자동 생성하는 AI 에이전트 프로젝트입니다.

## 개요

본 프로젝트는 음성 인식(STT)과 대규모 언어 모델(LLM)을 결합하여, 회의 현장의 목소리를 텍스트로 변환하고 화자 분리·정제·분류·요약을 거쳐 조직의 지식 창고인 **Confluence**에 회의록을 자동 반영하는 에이전트를 제공합니다.

상세한 프로젝트 배경, 목표, 타겟 사용자, 핵심 가치 및 워크플로우는 [기초컨셉정의서](docs/기초컨셉정의서.md)를 참조하세요.

## 기술 스택

| 구분 | 기술 |
|------|------|
| Framework | *(개발환경명세서 확정 후 기입)* |
| Language | *(개발환경명세서 확정 후 기입)* |
| Runtime | *(개발환경명세서 확정 후 기입)* |
| STT / 음성 처리 | *(개발환경명세서 확정 후 기입)* |
| LLM / 프롬프트 | *(개발환경명세서 확정 후 기입)* |
| 연동 | Confluence (회의록 게시) |
| Database | *(개발환경명세서 확정 후 기입)* |
| 기타 | *(개발환경명세서 확정 후 기입)* |

## 개발 환경 설정

### 사전 요구사항

- *(개발환경명세서 확정 후 기입)*
  - 예: Git, Docker, Python/Node 버전 등

### 설치

**macOS / Linux:**

```bash
# 저장소 클론
git clone https://github.com/ikarus1006/meetingNoteAgent.git
cd meetingNoteAgent

# 의존성 설치 (예시)
# pip install -r requirements.txt  또는  npm install
```

**Windows (PowerShell):**

```powershell
# 저장소 클론
git clone https://github.com/ikarus1006/meetingNoteAgent.git
cd meetingNoteAgent

# 의존성 설치 (예시)
# pip install -r requirements.txt  또는  npm install
```

### 실행

**로컬 개발 서버 / 에이전트 실행:**

```bash
# 실행 방법 (개발환경명세서 확정 후 구체 명령 기입)
# 예: python -m app.main  또는  npm run dev
```

**접속 정보:**

| 항목 | URL / 설명 |
|------|------------|
| *(앱/API URL 등)* | *(개발환경명세서 확정 후 기입)* |

### 로컬 DB / 외부 서비스 (해당 시)

- DB, 캐시, STT/LLM API 등 로컬 또는 개발용 서비스 실행 방법은 [개발환경명세서](docs/개발환경명세서.md)를 참조하세요.

### 배포 / 설치 (운영 환경)

- 배포 파이프라인, 환경 변수, 컨테이너/플랫폼별 설치 방법은 [개발환경명세서](docs/개발환경명세서.md)에 정리됩니다.

### 환경 변수

`.env` 또는 `.env.example` 예시 (프로젝트 루트):

```env
# 예시 (개발환경명세서 확정 후 실제 항목으로 교체)
# CONFLUENCE_BASE_URL=
# CONFLUENCE_TOKEN=
# STT_API_KEY=
# LLM_API_KEY=
```

실제 필수/선택 환경 변수 목록은 [개발환경명세서](docs/개발환경명세서.md)를 참조하세요.

## 프로젝트 구조

- `docs/` - 프로젝트 정책·명세·가이드 문서
  - [기초컨셉정의서](docs/기초컨셉정의서.md), [개발환경명세서](docs/개발환경명세서.md), [상세기능명세서](docs/상세기능명세서.md) 등
- `samples/` - 샘플 앱/화면 설명 및 실행 가이드
- `scripts/` - 유틸리티 스크립트 (예: `update_history_from_git.py` — HISTORY.md 커밋 히스토리 자동 갱신)
- *(소스 코드 디렉터리 구조는 개발환경명세서 및 구현 진행에 따라 추가)*

## 문서

- [기초컨셉정의서](docs/기초컨셉정의서.md) - 프로젝트 배경, 목표, 타겟 사용자, 핵심 가치, 워크플로우
- [개발환경명세서](docs/개발환경명세서.md) - 기술 스택, 시스템 구조, 디렉터리 구조, 배포/CI·CD, 운영 정책
- [상세기능명세서](docs/상세기능명세서.md) - 계정, 피드, 작성, 알림, 검색, 관리자 등 기능 명세
- [상세기능명세서(화면별)](docs/상세기능명세서(화면별).md) - 화면별 UI/UX 기능 명세
- [디자인컨셉정의서](docs/디자인컨셉정의서.md) - 리뉴얼 디자인 컨셉
- [UX/GUI 가이드](docs/UXGUI가이드.md) - 디자인 원칙, 레이아웃, 컴포넌트
- [데이터베이스스키마설계](docs/데이터베이스스키마설계.md) - DB 스키마 설계
- [HISTORY](HISTORY.md) - 작업별 요청·답변 및 커밋 히스토리 (커밋 히스토리는 `python scripts/update_history_from_git.py` 로 자동 갱신)

## 라이선스

[LICENSE.md](LICENSE.md) 참조
