import re
from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from extracao import Sugestao, extrair

app = FastAPI(title="Mapa da Consulta", version="0.2.2")
dated_line = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*[:–—-]\s*(.+)$")


class Relato(BaseModel):
    relato: str = Field(min_length=1, max_length=10000)


class Evento(BaseModel):
    original: str
    texto: str
    data: date | None = None


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def demo():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")


@app.post("/v1/linha-do-tempo", response_model=list[Evento])
def organizar(entrada: Relato):
    eventos = []
    for linha in entrada.relato.splitlines():
        if not linha.strip():
            continue

        evento = Evento(original=linha, texto=linha.strip())
        correspondencia = dated_line.fullmatch(evento.texto)
        if correspondencia:
            try:
                evento.data = date.fromisoformat(correspondencia[1])
            except ValueError:
                pass
            else:
                evento.texto = correspondencia[2]
        eventos.append(evento)

    if not eventos:
        raise HTTPException(422, "Escreva pelo menos um acontecimento.")

    return sorted(eventos, key=lambda evento: (evento.data is None, evento.data))


class RelatoLivre(Relato):
    data_referencia: date | None = None


@app.post("/v1/extrair-eventos", response_model=list[Sugestao])
def extrair_eventos(entrada: RelatoLivre):
    if not entrada.relato.strip():
        raise HTTPException(422, "Escreva um relato fictício.")
    return extrair(entrada.relato, entrada.data_referencia)
