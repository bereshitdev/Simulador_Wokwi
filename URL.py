 
 
import urequests

def buscar_clima():
   
    url = "https://api.open-meteo.com/v1/forecast?latitude=-12.67&longitude=-39.10&current_weather=true"
    try:
        res = urequests.get(url)
        dados = res.json() 
        temp = dados['current_weather']['temperature']
        res.close() 
        return f"{temp}C"
    except:
        return "Erro API"