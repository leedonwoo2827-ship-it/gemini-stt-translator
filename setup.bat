@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 STT 번역 도구 설치 스크립트
echo ========================================
echo.

echo 📦 패키지 설치 중...
pip install -r requirements.txt

echo.
echo ✅ 설치 완료!
echo.
echo 다음 단계:
echo 1. .env 파일을 생성하고 GEMINI_API_KEY를 입력하세요
echo 2. run_stt.bat 또는 run_translate.bat를 실행하세요
echo.
pause
