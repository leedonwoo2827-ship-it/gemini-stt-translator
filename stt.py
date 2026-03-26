#!/usr/bin/env python3
"""
음성 파일을 텍스트로 변환하는 스크립트 (Google Gemini API 사용)
"""

import sys
import os
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

def transcribe_audio(audio_file_path, output_file=None):
    """
    음성 파일을 텍스트로 변환

    Args:
        audio_file_path: 입력 음성 파일 경로 (.m4a, .mp3, .wav 등)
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
    audio_path = Path(audio_file_path)
    if not audio_path.exists():
        print(f"❌ 오류: 파일을 찾을 수 없습니다: {audio_file_path}")
        sys.exit(1)

    # 출력 파일명 생성
    if output_file is None:
        output_file = audio_path.stem + "_transcript.txt"

    print(f"🎤 음성 파일: {audio_path.name}")
    print(f"📄 변환 중... (Gemini API)")

    try:
        # Gemini API 설정
        genai.configure(api_key=api_key)

        # 음성 파일 업로드
        print("⬆️  파일 업로드 중...")
        audio_file = genai.upload_file(path=audio_file_path)

        # 모델 생성 및 변환 요청
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = """
        이 음성 파일의 내용을 한국어로 정확하게 텍스트로 변환해주세요.
        - 문장 부호를 적절히 사용해주세요
        - 단락을 구분해주세요
        - 변환된 텍스트만 출력하고 다른 설명은 제외해주세요
        """

        print("🤖 Gemini로 변환 중...")
        response = model.generate_content([prompt, audio_file])
        transcript = response.text

        # 업로드된 파일 삭제
        audio_file.delete()

        # 결과 저장
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(transcript)

        print(f"✅ 변환 완료!")
        print(f"📝 저장 위치: {output_file}")
        print(f"\n--- 대본 미리보기 ---")
        preview_length = min(500, len(transcript))
        print(transcript[:preview_length] + ("..." if len(transcript) > preview_length else ""))

    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("사용법: python stt.py <음성파일> [출력파일]")
        print("예시: python stt.py audio.m4a")
        print("예시: python stt.py audio.m4a transcript.txt")
        sys.exit(1)

    audio_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    transcribe_audio(audio_file, output_file)

if __name__ == "__main__":
    main()
