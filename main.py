import network
import urequests
import ujson
import time
from machine import Pin, I2C
import ssd1306
from URL import buscar_clima 
from bot_Clima import enviar_telegram 

# Configurando OLED, Led e a Placa
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
led = Pin(4, Pin.OUT)

# Funcao de conexao do Wi-Fi junto a led
def liga_wifi():
    print("A ligar ao Wi-Fi", end="")
    sta_if = network.WLAN(network.STA_IF)
    sta_if.active(True)
    sta_if.connect('Wokwi-GUEST', '')
    
    while not sta_if.isconnected():
        led.on()
        time.sleep(0.2)
        print(".", end="")
        led.off()
        time.sleep(0.2)
    
    print(" Conectado!")
    led.off()
    
    oled.fill(0)
    oled.text("Wifi 5G", 0, 0)
    oled.text("conectado!", 0, 15)
    oled.show()
    time.sleep(5)

# Tenta conectar ao Wi-Fi
try:
    liga_wifi()
except Exception as e:
    print(" Erro inicial:", e)

# Preparando a tela para buscar o Clima
oled.fill(0)
oled.text("Buscando Dados...", 0, 0)
oled.text("Aguarde...", 0, 15)
oled.show()

# Requisicao da API do Clima
clima = "Erro" # Valor padrao caso falhe
try:
    clima = buscar_clima()
    
    oled.fill(0)
    oled.text("Temperatura:", 0, 0)
    oled.text(clima, 0, 15)
    oled.show()
except Exception as a:
    print("Erro ao buscar clima:", a)

# Envio para o Telegram
print("Enviando mensagem para o telegram....")

# A f-string abaixo processa o texto e a variavel corretamente
envio = enviar_telegram(f" Clima: {clima}")

if envio:
    print("Enviado com sucesso!")
else:
    print("Erro ao enviar")