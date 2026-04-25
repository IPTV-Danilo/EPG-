from bs4 import BeautifulSoup
from datetime import datetime

def parsear_grilla(html):
    soup = BeautifulSoup(html, "lxml")

    programas = []

    # 🔴 IMPORTANTE:
    # Tenés que inspeccionar el HTML real
    # Esto es una base adaptable

    items = soup.find_all("div", class_="program")

    for item in items:
        titulo = item.get_text(strip=True)

        hora_inicio = item.get("data-start")
        hora_fin = item.get("data-end")
        canal = item.get("data-channel")

        if not titulo or not hora_inicio:
            continue

        programas.append({
            "title": titulo,
            "start": hora_inicio,
            "stop": hora_fin,
            "channel": canal
        })

    return programas
