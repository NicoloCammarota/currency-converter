import requests

def valuteValide(valute):
    if valute in ["USD", "EUR", "GBP", "JPY", "CHF"]:
        return True
    else:
        return False
    
while True:
    print("Inserisci la valuta da convertire (es. USD, EUR): ")
    valuta1 = input().strip().upper()
    if valuteValide(valuta1):
        print("Valuta 1 valida!")
        break
    else:
        print("Valuta di partenza non valida. Riprova.")
        
    
while True:
    print("Inserisci la valuta di arrivo (es. USD, EUR): ")
    valuta2 = input().strip().upper()
    if valuteValide(valuta2):
        if valuta2 == valuta1:
            print("La valuta di arrivo non può essere uguale a quella di partenza. Riprova.")
        else:
          print("Valuta 2 valida!")
          break
    else:
       print("Valuta di arrivo non valida. Riprova.")

while True:
    print("inserisci l'importo da convertire: ")
    try:
        importo = float(input().strip())
        if importo  >= 0.1:
            print("Importo valido!")
            break
        else:
            print("L'importo deve essere maggiore o uguale a 0.1.")
    except ValueError:
        print("L'importo deve essere un numero.")
        continue
           

params = {
    'from': valuta1,
    'to': valuta2,
    'amount': importo
}

try:
  r =  requests.get("https://api.frankfurter.app/latest", params=params)
  r.raise_for_status()  
  risposta = r.json()
  conversione = risposta['rates'][valuta2]

except KeyError:
    print("Errore nella risposta dell'API: chiave mancante.")
    exit(1)    

except requests.exceptions.RequestException as e:
    print(f"Errore nella richiesta: {e}")
    exit(1)

print(f"{importo} {valuta1} equivalgono a {conversione:.2f} {valuta2}.")
print(f"Tasso di conversione: 1 {valuta1} = {conversione/importo:.4f} {valuta2}.")