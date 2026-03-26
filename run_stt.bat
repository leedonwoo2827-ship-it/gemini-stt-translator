@echo off
chcp 65001 >nul
echo ========================================
echo 🎤 음성 → 텍스트 변환 (STT)
echo ========================================
echo.

if "%~1"=="" (
    echo 사용법: run_stt.bat [음성파일]
    echo 예시: run_stt.bat audio.m4a
    echo.
    echo 또는 파일을 이 배치 파일에 드래그앤드롭 하세요!
    echo.
    pause
    exit /b 1
)

echo 🎤 입력 파일: %~1
echo.

python stt.py "%~1"

echo.
echo 완료! 엔터를 눌러 종료하세요.
pause
