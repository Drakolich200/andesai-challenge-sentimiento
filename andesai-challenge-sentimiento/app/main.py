from fastapi import FastAPI
from pydantic import BaseModel
from textblob import TextBlob
from textblob.exceptions import NotTranslated

app = FastAPI()

class EntradaSentimiento(BaseModel):
    texto: str

class RespuestaSentimiento(BaseModel):
    sentimiento: str
    puntuacion: float
    emoji: str

def analizar_sentimiento(texto: str):
    try:
        blob = TextBlob(texto)
        blob = blob.translate(to='en')  # Traducción al inglés para análisis
        puntuacion = blob.sentiment.polarity
    except Exception:
        puntuacion = 0.0

    if puntuacion > 0.2:
        return "Positivo", puntuacion, "😊"
    elif puntuacion < -0.2:
        return "Negativo", puntuacion, "😠"
    else:
        return "Mixto", puntuacion, "😐"

@app.post("/sentimiento", response_model=RespuestaSentimiento)
def sentimiento(data: EntradaSentimiento):
    sentimiento, puntuacion, emoji = analizar_sentimiento(data.texto)
    return RespuestaSentimiento(sentimiento=sentimiento, puntuacion=round(puntuacion, 2), emoji=emoji)
