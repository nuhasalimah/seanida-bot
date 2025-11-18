import google.generativeai as genai
import os

# Konfigurasi API Gemini menggunakan .env
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

async def generate_text(prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan teks jawabannya."""
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Terjadi error saat memproses AI: {e}"
