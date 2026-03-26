#!/bin/bash
echo "========================================"
echo "🎯 전체 워크플로우 실행"
echo "   (음성 → 영어 텍스트 → 한국어 번역)"
echo "========================================"
echo

if [ -z "$1" ]; then
    echo "사용법: ./run_all.sh [음성파일]"
    echo "예시: ./run_all.sh audio.m4a"
    echo
    exit 1
fi

echo "🎤 입력 파일: $1"
echo

echo "========================================"
echo "1단계: 음성 → 영어 텍스트 변환"
echo "========================================"
python stt.py "$1"

if [ $? -ne 0 ]; then
    echo
    echo "❌ STT 변환 실패!"
    exit 1
fi

echo
echo "========================================"
echo "2단계: 영어 텍스트 → 한국어 번역"
echo "========================================"

filename=$(basename "$1" | sed 's/\.[^.]*$//')
transcript="${filename}_transcript.txt"

if [ -f "$transcript" ]; then
    python translate.py "$transcript"
else
    echo "❌ 변환된 텍스트 파일을 찾을 수 없습니다: $transcript"
    exit 1
fi

echo
echo "========================================"
echo "🎉 모든 작업 완료!"
echo "========================================"
echo
