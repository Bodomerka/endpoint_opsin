from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Дозволяє CORS (щоб Builder міг викликати)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/get-smiles")
def get_smiles(compound_name: str):
    """
    Отримує SMILES-рядок для хімічної сполуки з OPSIN API.
    """
    try:
        url = f"https://opsin.ch.cam.ac.uk/opsin/{compound_name}.smi"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        smiles = response.text.strip()
        return {"smiles": smiles}
    except Exception as e:
        return {"error": str(e)}
