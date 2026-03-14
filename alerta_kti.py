import requests
import time
import winsound
from plyer import notification
from datetime import datetime

TOKEN = "0xd1fB56e6aEe842708392f2c8ee948bDfABae3AFE"

BOT_TOKEN = "8337649545:AAE417-i8OmuvhpRCyC9tl3gpJF2k54_QFg"
CHAT_ID = "7313391610"

PRECO_COMPRA = 0.0001800
PRECO_VENDA = 0.0003300

modo = "esperando_compra"


def enviar_telegram(msg):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": msg
    })


def popup(msg):

    notification.notify(
        title="Alerta KTI",
        message=msg,
        timeout=10
    )


def som():

    winsound.Beep(1500, 800)


def buscar_preco():

    url = f"https://api.dexscreener.com/latest/dex/tokens/{TOKEN}"

    r = requests.get(url)

    if r.status_code != 200:
        return None

    data = r.json()

    maior_liq = 0
    preco = None

    for pair in data["pairs"]:

        liq = pair["liquidity"]["usd"]

        if liq and liq > maior_liq:

            maior_liq = liq
            preco = float(pair["priceUsd"])

    return preco


print("Robô KTI iniciado...")
print("Modo inicial: esperando compra\n")

while True:

    preco = buscar_preco()

    if preco:

        agora = datetime.now().strftime("%H:%M:%S")

        print(f"[{agora}] Preço atual: {preco} | Modo: {modo}")

        # =====================
        # MODO ESPERANDO COMPRA
        # =====================

        if modo == "esperando_compra":

            if preco <= PRECO_COMPRA:

                msg = f"""
🟢 COMPRA DETECTADA

Preço KTI: {preco}

Abaixo de {PRECO_COMPRA}

Modo alterado para: COMPRADO
"""

                enviar_telegram(msg)
                popup(msg)
                som()

                modo = "comprado"

        # =====================
        # MODO COMPRADO
        # =====================

        elif modo == "comprado":

            if preco >= PRECO_VENDA:

                msg = f"""
🔴 VENDA DETECTADA

Preço KTI: {preco}

Acima de {PRECO_VENDA}

Modo alterado para: ESPERANDO COMPRA
"""

                enviar_telegram(msg)
                popup(msg)
                som()

                modo = "esperando_compra"

    else:

        print("Erro ao buscar preço")

    time.sleep(30)