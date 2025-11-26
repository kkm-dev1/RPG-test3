# GitHub Pages 배포 가이드

이 가이드는 PyGBag으로 빌드한 웹 게임을 GitHub Pages에 배포하는 방법을 설명합니다.

## 📋 사전 요구사항

1. GitHub 계정
2. Git이 설치된 로컬 환경
3. Python 3.10 이상

## 🚀 자동 배포 (GitHub Actions)

가장 간단한 방법입니다. 코드를 푸시하면 자동으로 빌드되고 배포됩니다.

### 1단계: GitHub 저장소 생성

1. GitHub에서 새 저장소 생성
2. 저장소 이름 입력 (예: `rpg-web-game`)
3. Public 또는 Private 선택

### 2단계: 프로젝트를 GitHub에 푸시

```bash
# 현재 디렉토리에서
git init
git add .
git commit -m "Initial commit: Web RPG Game"
git branch -M main
git remote add origin https://github.com/[사용자명]/[저장소명].git
git push -u origin main
```

### 3단계: GitHub Pages 활성화

1. GitHub 저장소 페이지에서 **Settings** 탭 클릭
2. 왼쪽 메뉴에서 **Pages** 선택
3. **Source** 섹션에서:
   - **Deploy from a branch** 선택
   - Branch: `gh-pages` 또는 **GitHub Actions** 선택 (권장)
4. **Save** 클릭

### 4단계: 배포 확인

1. 저장소의 **Actions** 탭으로 이동
2. "Build and Deploy to GitHub Pages" 워크플로우 실행 확인
3. 완료되면 녹색 체크 표시가 나타남
4. **Settings → Pages**에서 배포된 URL 확인
   - 예: `https://[사용자명].github.io/[저장소명]/`

## 🛠️ 수동 배포

GitHub Actions 대신 수동으로 빌드하고 배포할 수 있습니다.

### 1단계: 로컬에서 빌드

```bash
# PyGBag 설치 (이미 설치되어 있다면 생략)
pip install pygbag

# 게임 빌드
pygbag --build main.py
```

### 2단계: 빌드 결과 확인

`build/web/` 폴더에 다음 파일들이 생성됩니다:
- `index.html`
- `main.js`
- `main.data`
- `main.wasm`

### 3단계: gh-pages 브랜치에 배포

```bash
# 빌드된 파일들을 루트로 복사하거나
# gh-pages 브랜치 생성
git checkout -b gh-pages

# 빌드 파일 추가
git add build/web/*
git commit -m "Deploy game to GitHub Pages"
git push origin gh-pages
```

### 4단계: GitHub Pages 설정

1. **Settings → Pages**
2. Source: `gh-pages` 브랜치 선택
3. Folder: `/build/web` 또는 `/` (파일 위치에 따라)

## 🔧 문제 해결

### 빌드가 실패하는 경우

1. **Python 버전 확인**
   ```bash
   python --version  # 3.10 이상이어야 함
   ```

2. **의존성 설치 확인**
   ```bash
   pip install -r requirements.txt
   pip install pygbag
   ```

3. **로컬에서 먼저 테스트**
   ```bash
   pygbag main.py
   ```
   로컬에서 작동하지 않으면 GitHub Actions도 실패합니다.

### 페이지가 로드되지 않는 경우

1. **빌드 완료 확인**
   - Actions 탭에서 워크플로우가 성공적으로 완료되었는지 확인

2. **파일 경로 확인**
   - `index.html`이 루트에 있는지 확인
   - 대소문자 구분 확인

3. **브라우저 캐시 삭제**
   - Ctrl+F5 (Windows) 또는 Cmd+Shift+R (Mac)

### CORS 오류가 발생하는 경우

GitHub Pages는 HTTPS로 서비스되므로 대부분의 문제가 해결됩니다.
만약 문제가 있다면 `pyproject.toml`을 확인하세요.

## 📱 모바일에서 접속

GitHub Pages로 배포된 게임은 모바일 브라우저에서도 접속 가능합니다:
- `https://[사용자명].github.io/[저장소명]/`

모바일 브라우저는 대부분 WebAssembly를 지원하므로 바로 플레이할 수 있습니다.

## 🔄 업데이트 배포

코드를 수정한 후:

```bash
git add .
git commit -m "게임 업데이트"
git push origin main
```

자동으로 재배포됩니다 (GitHub Actions 사용 시).

## 📚 추가 리소스

- [PyGBag 공식 문서](https://github.com/pygame-web/pygbag)
- [GitHub Pages 문서](https://docs.github.com/pages)
- [Arcade 라이브러리 문서](https://api.arcade.academy/)

