import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY", "")

if GEMINI_API_KEY:
    os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY

MODEL_NAME = "gemini-2.5-flash-lite"

FILE_PRODUTOS = DATA_DIR / "produtos_financeiros.json"
FILE_PERFIL = DATA_DIR / "perfil_investidor.json"
FILE_TRANSACOES = DATA_DIR / "transacoes.csv"