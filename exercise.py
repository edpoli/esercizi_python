from collections import Counter

testo = "La filosofia è la madre di tutte le scienze e la filosofia è vita"

def analizza_testo(test):
    parole= testo.lower().split()
    totale = len(parole)
    conteggio = Counter(parole)
    uniche = len(conteggio)
    piu_frequente = conteggio.most_common(1)[0][0]
    lunghezza_media= round(sum(len(p) for p in parole) / totale, 2)
    

    return {
        "parole": totale,
        "uniche": uniche,
        "più_frequente": piu_frequente,
        "lunghezza_media": lunghezza_media
    }

risultato = analizza_testo(testo)
print(risultato)