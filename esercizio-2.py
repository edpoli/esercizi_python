from collections import Counter

contatti = [
    {"nome": "Marco", "città": "Roma", "età": 30},
    {"nome": "Giulia", "città": "Milano", "età": 25},
    {"nome": "Luca", "città": "Roma", "età": 35},
    {"nome": "Anna", "città": "Napoli", "età": 28},
    {"nome": "Sara", "città": "Milano", "età": 32},
]

def  gestisci_rubrica(contatti, operazione, **kwargs):
    if operazione == "cerca":
        risultati = []
        for contatto in contatti:
            corrisponde = True                        
            for chiave, valore in kwargs.items():
                if contatto[chiave] != valore:        
                    corrisponde = False               
            if corrisponde:                          
                risultati.append(contatto)
        return risultati
    elif operazione == "statistiche":
        eta_media = round(sum(c["età"] for c in contatti) / len(contatti), 1) 
        conteggio_citta = dict(Counter(c["città"] for c in contatti))
        return {
            "età_media": eta_media,
            "per_città": conteggio_citta
        }
    elif operazione == "ordina":
        campo = kwargs["campo"]
    return sorted(contatti, key=lambda x: x[campo])

print(gestisci_rubrica(contatti, "cerca", città ="Roma"))
print(gestisci_rubrica(contatti, "statistiche"))
print(gestisci_rubrica(contatti, "ordina", campo ="età"))