# 웹 RPG 게임

Python, Arcade, PyGBag을 사용한 모바일/PC 호환 웹 RPG 게임

## 🚀 빠른 시작

### 온라인에서 플레이하기

GitHub Pages를 통해 웹에서 바로 플레이할 수 있습니다!

**👉 [빠른 시작 가이드 보기](QUICK_START.md)** - 5분 만에 배포하기

**👉 [상세 배포 가이드 보기](DEPLOY.md)** - 자세한 배포 방법

간단 요약:
1. 이 코드를 GitHub 저장소에 푸시
2. Settings → Pages에서 GitHub Actions 선택
3. Actions 탭에서 빌드 완료 대기
4. `https://[사용자명].github.io/[저장소명]/` 에서 게임 플레이!

## 📦 설치 방법

```bash
pip install -r requirements.txt
```

## 🎮 실행 방법

### 로컬 테스트
```bash
python main.py
```

### 웹으로 빌드 및 로컬 실행
```bash
pygbag main.py
```
웹 브라우저에서 게임이 실행됩니다.

### GitHub Pages에 배포하기

#### 방법 1: GitHub Actions를 통한 자동 배포 (권장)

1. **GitHub 저장소 생성 및 푸시**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/[사용자명]/[저장소명].git
   git push -u origin main
   ```

2. **GitHub Pages 활성화**
   - 저장소의 **Settings** 탭으로 이동
   - 왼쪽 메뉴에서 **Pages** 선택
   - **Source**에서 "GitHub Actions" 선택
   - 저장하면 자동으로 워크플로우가 실행됩니다

3. **배포 확인**
   - **Actions** 탭에서 빌드 진행 상황 확인
   - 완료되면 `https://[사용자명].github.io/[저장소명]/` 에서 게임 플레이 가능

#### 방법 2: 수동 빌드 및 배포

1. **로컬에서 빌드**
   ```bash
   pygbag --build main.py
   ```

2. **빌드된 파일 확인**
   - `build/web/` 폴더에 빌드된 파일들이 생성됩니다

3. **gh-pages 브랜치에 배포**
   ```bash
   git checkout -b gh-pages
   git add build/web/*
   git commit -m "Deploy to GitHub Pages"
   git push origin gh-pages
   ```

4. **GitHub Pages 설정**
   - 저장소 Settings → Pages
   - Source에서 `gh-pages` 브랜치 선택
   - `/build/web` 폴더 선택 (또는 빌드 파일을 루트로 이동)

## 게임 컨트롤

### PC
- WASD 또는 방향키: 이동
- 스페이스바: 공격/상호작용
- I: 인벤토리 열기/닫기

### 모바일
- 화면 터치: 이동 (터치한 방향으로 이동)
- 공격 버튼: 공격
- 인벤토리 버튼: 인벤토리

## 게임 특징

- 플레이어 레벨업 시스템
- 적 NPC와의 전투
- 아이템 인벤토리
- 체력 및 경험치 시스템
- 반응형 UI (모바일/PC 자동 조정)

