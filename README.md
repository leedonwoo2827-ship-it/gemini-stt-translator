# 음성-텍스트 변환 (STT) & 영어-한국어 번역

Google Gemini API를 사용하여 음성 파일을 텍스트로 변환하고 번역합니다.

## 설치 방법

1. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

2. Gemini API 키 설정:
   - [Google AI Studio](https://aistudio.google.com/app/apikey)에서 API 키 발급 (무료!)
   - `.env` 파일 생성:
```bash
cp .env.example .env
```
   - `.env` 파일을 열어서 API 키 입력:
```
GEMINI_API_KEY=your-actual-api-key-here
```

## 빠른 시작

### 방법 1: 배치 파일 사용 (Windows - 가장 쉬움!)

```bash
# 1. 설치 (처음 한 번만)
setup.bat

# 2. 음성 파일을 run_stt.bat에 드래그앤드롭
# 또는
run_stt.bat South_Korea_Dismantles_The_Factory_School_Model.m4a

# 3. 텍스트 파일을 run_translate.bat에 드래그앤드롭
# 또는
run_translate.bat South_Korea_Dismantles_The_Factory_School_Model_transcript.txt

# 전체 워크플로우 한 번에 실행
run_all.bat South_Korea_Dismantles_The_Factory_School_Model.m4a
```

### 방법 2: 셸 스크립트 사용 (Mac/Linux)

```bash
# 1. 설치 (처음 한 번만)
./setup.sh

# 2. 음성 → 영어 텍스트 변환
./run_stt.sh South_Korea_Dismantles_The_Factory_School_Model.m4a

# 3. 영어 텍스트 → 한국어 번역
./run_translate.sh South_Korea_Dismantles_The_Factory_School_Model_transcript.txt

# 전체 워크플로우 한 번에 실행
./run_all.sh South_Korea_Dismantles_The_Factory_School_Model.m4a
```

### 방법 3: 터미널 명령어 (모든 OS)

```bash
# 패키지 설치 (처음 한 번만)
pip install -r requirements.txt

# 음성 → 영어 텍스트 변환
python stt.py South_Korea_Dismantles_The_Factory_School_Model.m4a

# 영어 텍스트 → 한국어 번역
python translate.py South_Korea_Dismantles_The_Factory_School_Model_transcript.txt
```

## 사용 방법

### 1. 음성을 텍스트로 변환 (STT)

```bash
# 기본 사용 (결과는 원본파일명_transcript.txt로 저장)
python stt.py South_Korea_Dismantles_The_Factory_School_Model.m4a

# 출력 파일명 지정
python stt.py audio.m4a output.txt
```

### 2. 영어 텍스트를 한국어로 번역

```bash
# 기본 사용 (결과는 원본파일명_ko.txt로 저장)
python translate.py South_Korea_Dismantles_The_Factory_School_Model_transcript.txt

# 출력 파일명 지정
python translate.py english.txt korean.txt
```

### 3. 전체 워크플로우 (음성 → 영어 텍스트 → 한국어 번역)

```bash
# 1단계: 음성을 텍스트로 변환
python stt.py audio.m4a

# 2단계: 영어 텍스트를 한국어로 번역
python translate.py audio_transcript.txt
```

## 지원 파일 형식

- M4A
- MP3
- WAV
- MP4
- MPEG
- MPGA
- WEBM
- FLAC
- AAC
- OGG

## 비용 및 할당량

Gemini API 무료 플랜:
- 분당 15 요청
- 하루 1,500 요청
- 월 150만 요청
- **완전 무료!**

## 특징

- Gemini 2.5 Flash 모델 사용으로 빠른 처리 속도
- 한국어 지원 우수
- 자동 문장 부호 및 단락 구분
- 음성 파일 자동 업로드 및 삭제
- 자연스러운 한국어 번역
- 문맥 기반 전문 용어 번역
