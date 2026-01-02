import urequests

def enviar_telegram(mensagem):
    token = "Seu token aqui"
    chat_id = "Seu chat id aqui"
    
    # Limpeza manual de caracteres que costumam dar Erro 400
    msg_limpa = mensagem.replace(" ", "%20").replace("°", "%C2%B0").replace("\n", "%0A")
    
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={msg_limpa}"
    
    try:
        res = urequests.get(url)
        print(f"Status Telegram: {res.status_code}") # Vai imprimir 200 se der certo
        if res.status_code == 400:
            print("Erro 400: Verifique se o Chat ID está correto e se você deu /start no bot.")
        res.close()
        return res.status_code == 200
    except:
        return False