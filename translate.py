#!/usr/bin/env python3
"""
영어 텍스트를 한국어로 번역하는 스크립트 (Google Gemini API 사용)
"""

import sys
import os
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

def translate_text(input_file_path, output_file=None):
    """
    영어 텍스트를 한국어로 번역

    Args:
        input_file_path: 입력 텍스트 파일 경로
        output_file: 출력 텍스트 파일 경로 (선택사항)
    """
    # API 키 확인
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ 오류: GEMINI_API_KEY 환경변수가 설정되지 않았습니다.")
        print("   .env 파일을 만들거나 환경변수를 설정해주세요.")
        print("   예: GEMINI_API_KEY='your-api-key'")
        sys.exit(1)

    # 파일 존재 확인
    input_path = Path(input_file_path)
    if not input_path.exists():
        print(f"❌ 오류: 파일을 찾을 수 없습니다: {input_file_path}")
        sys.exit(1)

    # 출력 파일명 생성
    if output_file is None:
        output_file = input_path.stem + "_ko.txt"

    print(f"📄 입력 파일: {input_path.name}")
    print(f"🔄 번역 중... (Gemini API)")

    try:
        # Gemini API 설정
        genai.configure(api_key=api_key)

        # 텍스트 파일 읽기
        with open(input_file_path, "r", encoding="utf-8") as f:
            english_text = f.read()

        print(f"📝 원문 길이: {len(english_text)} 글자")

        # 모델 생성 및 번역 요청
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
다음 영어 텍스트를 자연스러운 한국어로 번역해주세요.

번역 시 주의사항:
- 문맥을 고려하여 자연스럽게 번역해주세요
- 전문 용어는 적절한 한국어 표현을 사용해주세요
- 원문의 뉘앙스와 의미를 최대한 살려주세요
- 번역된 텍스트만 출력하고 다른 설명은 제외해주세요

영어 원문:
{english_text}
"""

        print("🤖 Gemini로 번역 중...")
        response = model.generate_content(prompt)
        translated_text = response.text

        # 결과 저장
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(translated_text)

        print(f"✅ 번역 완료!")
        print(f"📝 저장 위치: {output_file}")
        print(f"📊 번역 길이: {len(translated_text)} 글자")
        print(f"\n--- 번역 미리보기 ---")
        preview_length = min(500, len(translated_text))
        print(translated_text[:preview_length] + ("..." if len(translated_text) > preview_length else ""))

    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("사용법: python translate.py <영어텍스트파일> [출력파일]")
        print("예시: python translate.py transcript.txt")
        print("예시: python translate.py transcript.txt korean.txt")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    translate_text(input_file, output_file)

if __name__ == "__main__":
    main()
