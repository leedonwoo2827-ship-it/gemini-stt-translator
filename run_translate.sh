#!/bin/bash
echo "========================================"
echo "🌐 영어 → 한국어 번역"
echo "========================================"
echo

if [ -z "$1" ]; then
    echo "사용법: ./run_translate.sh [텍스트파일]"
    echo "예시: ./run_translate.sh transcript.txt"
    echo
    exit 1
fi

echo "📄 입력 파일: $1"
echo

python translate.py "$1"

echo
echo "완료!"
