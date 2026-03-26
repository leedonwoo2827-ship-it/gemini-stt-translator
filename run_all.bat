@echo off
chcp 65001 >nul
echo ========================================
echo 🎯 전체 워크플로우 실행
echo    (음성 → 영어 텍스트 → 한국어 번역)
echo ========================================
echo.

if "%~1"=="" (
    echo 사용법: run_all.bat [음성파일]
    echo 예시: run_all.bat audio.m4a
    echo.
    echo 또는 파일을 이 배치 파일에 드래그앤드롭 하세요!
    echo.
    pause
    exit /b 1
)

echo 🎤 입력 파일: %~1
echo.

echo ========================================
echo 1단계: 음성 → 영어 텍스트 변환
echo ========================================
python stt.py "%~1"

if errorlevel 1 (
    echo.
    echo ❌ STT 변환 실패!
    pause
    exit /b 1
)

echo.
echo ========================================
echo 2단계: 영어 텍스트 → 한국어 번역
echo ========================================

set "filename=%~n1"
set "transcript=%filename%_transcript.txt"

if exist "%transcript%" (
    python translate.py "%transcript%"
) else (
    echo ❌ 변환된 텍스트 파일을 찾을 수 없습니다: %transcript%
    pause
    exit /b 1
)

echo.
echo ========================================
echo 🎉 모든 작업 완료!
echo ========================================
echo.
pause
