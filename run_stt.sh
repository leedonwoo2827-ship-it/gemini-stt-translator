#!/bin/bash
echo "========================================"
echo "🎤 음성 → 텍스트 변환 (STT)"
echo "========================================"
echo

if [ -z "$1" ]; then
    echo "사용법: ./run_stt.sh [음성파일]"
    echo "예시: ./run_stt.sh audio.m4a"
    echo
    exit 1
fi

echo "🎤 입력 파일: $1"
echo

python stt.py "$1"

echo
echo "완료!"
