import requests
import time

API_KEY = "AC5594be456c7f12980011aa4bfc737907"
SERVICE = "whatsapp" # Hangi platform için doğrulama yapacaksan
COUNTRY = "tr"

def numara_al():
    # Servis üzerinden geçici bir numara kiralama isteği
    print("Numara kiralanıyor...")
    # response = requests.get(f"https://api.servis.com/getNumber?api_key={API_KEY}&service={SERVICE}")
    # return response.json()
    return {"id": "12345", "number": "+905071839334"}

def sms_bekle(activation_id):
    print("SMS bekleniyor (60 saniye)...")
    for _ in range(12): # 5 saniyede bir kontrol, toplam 1 dakika
        # response = requests.get(f"https://api.servis.com/getStatus?api_key={API_KEY}&id={activation_id}")
        # if "STATUS_OK" in response.text:
        #     return response.text.split(":")[1]
        time.sleep(5)
    return None

# Ana Akış
numara_bilgisi = numara_al()
print(f"Kullanılacak Numara: {numara_bilgisi['number']}")

kod = sms_bekle(numara_bilgisi['id'])
if kod:
    print(f"Doğrulama Kodun: {kod}")
else:
    print("Zaman aşımı: SMS gelmedi.")
