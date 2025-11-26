# 🚀 빠른 시작 가이드

GitHub를 통해 웹에서 게임을 실행하는 가장 간단한 방법입니다.

## 📝 단계별 가이드

### 1단계: GitHub 저장소 생성

1. [GitHub](https://github.com)에 로그인
2. 우측 상단의 **+** 버튼 클릭 → **New repository**
3. 저장소 이름 입력 (예: `rpg-web-game`)
4. **Public** 또는 **Private** 선택
5. **Create repository** 클릭

### 2단계: 코드 업로드

#### 방법 A: GitHub 웹 인터페이스 사용 (초보자용)

1. 저장소 페이지에서 **uploading an existing file** 클릭
2. 이 프로젝트의 모든 파일 드래그 앤 드롭
3. 하단의 **Commit changes** 클릭

#### 방법 B: Git 명령어 사용 (개발자용)

```bash
# 프로젝트 디렉토리에서
git init
git add .
git commit -m "Initial commit: Web RPG Game"
git branch -M main
git remote add origin https://github.com/[사용자명]/[저장소명].git
git push -u origin main
```

### 3단계: GitHub Pages 활성화

1. 저장소 페이지에서 **Settings** 탭 클릭
2. 왼쪽 메뉴에서 **Pages** 선택
3. **Source** 섹션:
   - **Deploy from a branch** 대신 **GitHub Actions** 선택 (권장)
   - 또는 **Deploy from a branch** 선택 후 Branch를 `gh-pages`로 설정
4. **Save** 클릭

### 4단계: 자동 빌드 확인

1. 저장소 상단의 **Actions** 탭 클릭
2. "Build and Deploy to GitHub Pages" 워크플로우가 실행되는지 확인
3. 초록색 체크 표시가 나타날 때까지 대기 (약 2-5분)

### 5단계: 게임 플레이!

1. **Settings** → **Pages**로 돌아가기
2. 상단에 표시된 URL 클릭
   - 예: `https://[사용자명].github.io/[저장소명]/`
3. 게임이 브라우저에서 실행됩니다! 🎮

## 🎯 URL 형식

배포가 완료되면 다음 형식의 URL로 접속할 수 있습니다:
```
https://[사용자명].github.io/[저장소명]/
```

예시:
- 사용자명: `johndoe`
- 저장소명: `rpg-web-game`
- URL: `https://johndoe.github.io/rpg-web-game/`

## 🔄 업데이트하기

코드를 수정한 후 다시 푸시하면 자동으로 재배포됩니다:

```bash
git add .
git commit -m "게임 업데이트"
git push
```

GitHub Actions가 자동으로 다시 빌드하고 배포합니다.

## ❓ 문제 해결

### 빌드가 실패하는 경우

1. **Actions 탭에서 오류 확인**
   - 빨간색 X 표시를 클릭하여 상세 오류 확인
2. **로컬에서 먼저 테스트**
   ```bash
   python main.py
   ```
   로컬에서 작동하지 않으면 GitHub에서도 실패합니다.

### 페이지가 404 오류를 표시하는 경우

1. **빌드 완료 확인** - Actions 탭에서 성공했는지 확인
2. **몇 분 대기** - 배포 완료까지 2-3분 소요될 수 있음
3. **브라우저 캐시 삭제** - Ctrl+F5 (Windows) 또는 Cmd+Shift+R (Mac)

### 모바일에서 접속

생성된 URL을 모바일 브라우저에서 열면 모바일 버전으로 자동 실행됩니다!

## 📚 더 자세한 정보

자세한 배포 가이드는 [DEPLOY.md](DEPLOY.md)를 참고하세요.

