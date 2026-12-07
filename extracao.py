import re
from datetime import date, timedelta

from pydantic import BaseModel


class Sugestao(BaseModel):
    trecho_original: str
    data: date | None = None
    periodo: str | None = None
    revisar: bool = False


_MESES = (
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro"
).split()
_DIAS = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")
_DATA_EXTENSA = r"(\d{1,2}) de (" + "|".join(_MESES) + r") de (\d{4})"
_REFERENCIA_TEMPORAL = (
    rf"(?:hoje|ontem|anteontem|\d{{4}}-\d{{2}}-\d{{2}}|{_DATA_EXTENSA}|"
    rf"(?:{'|'.join(_DIAS)})(?:-feira)?(?: passad[ao])?|dia \d{{1,2}})"
)
_DATAS_ALTERNATIVAS = re.compile(
    rf"\b{_REFERENCIA_TEMPORAL}\s*,?\s+ou\s+(?:(?:em|na|no)\s+)?{_REFERENCIA_TEMPORAL}\b"
)

_MARCADORES = (
    r"hoje|ontem|anteontem|naquel[ae]|no dia seguinte|[àa] (?:noite|tarde)|"
    r"de manhã|(?:na|no) (?:segunda|terça|quarta|quinta|sexta|sábado|domingo)|"
    r"acho que|talvez|em \d"
)
_DIVISAO = re.compile(
    rf"[.!?;\n]+\s*|,?\s+(?:e|mas)\s+(?=(?:{_MARCADORES})\b)",
    re.IGNORECASE,
)


def _data_do_trecho(trecho: str, referencia: date | None, anterior: date | None) -> date | None:
    if re.search(r"\b(?:acho|talvez|não lembro|sem lembrar)\b", trecho):
        return None
    if _DATAS_ALTERNATIVAS.search(trecho):
        return None
    iso = re.search(r"\b\d{4}-\d{2}-\d{2}\b", trecho)
    extensa = re.search(rf"\b{_DATA_EXTENSA}\b", trecho)
    try:
        if iso:
            return date.fromisoformat(iso[0])
        if extensa:
            dia, mes, ano = extensa.groups()
            return date(int(ano), _MESES.index(mes) + 1, int(dia))
        if anterior and re.search(r"\b(?:do mesmo dia|naquel[ae] mesm[ao])\b", trecho):
            return anterior
        if anterior and "no dia seguinte" in trecho:
            return anterior + timedelta(days=1)
        if referencia:
            for palavra, dias in (("anteontem", 2), ("ontem", 1), ("hoje", 0)):
                if re.search(rf"\b{palavra}\b", trecho):
                    return referencia - timedelta(days=dias)
            passado = re.search(r"\b(" + "|".join(_DIAS) + r")(?:-feira)? passad[ao]\b", trecho)
            if passado:
                intervalo = (referencia.weekday() - _DIAS.index(passado[1])) % 7 or 7
                return referencia - timedelta(days=intervalo)
    except (ValueError, OverflowError):
        return None
    return None


def extrair(relato: str, referencia: date | None) -> list[Sugestao]:
    sugestoes = []
    anterior = None
    for trecho in _DIVISAO.split(relato):
        trecho = trecho.strip(" \t\r\n,")
        if not trecho:
            continue
        normalizado = trecho.casefold()
        if re.match(r"^(?:não\b|quero (?:perguntar|saber)\b)", normalizado):
            continue
        data = _data_do_trecho(normalizado, referencia, anterior)
        periodo = re.search(r"\b(?:manhã|tarde|noite)\b", normalizado)
        sugestoes.append(Sugestao(
            trecho_original=trecho,
            data=data,
            periodo=periodo[0] if periodo else None,
            revisar=data is None,
        ))
        anterior = data
    return sugestoes
