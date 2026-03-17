# Ogni libro ha: titolo, autore, pagine, letto (True/False)
class Libro:
    def __init__(self, titolo, autore, pagine, letto = False):
        self.titolo = titolo
        self.autore=autore
        self.pagine=pagine
        self.letto= letto

    def __str__(self):
        stato = "Letto ✅" if self.letto else "Da leggere 📚"
        return f'📖 "{self.titolo}" di {self.autore} ({self.pagine} pag.) - {stato}'


libro = Libro("La banalità del male", "Hannah Arendt", 320)

# 📖 "La banalità del male" di Hannah Arendt (320 pag.) - Da leggere



class Libreria:
    def __init__(self, nome):
        self.nome = nome
        self.libri = []
    def aggiungi (self, libro):
        self.libri.append(libro)
    
    def cerca (self,**kwargs):
        risultati = []
        for libro in self.libri :
            corrisponde = True                        
            for chiave, valore in kwargs.items():
                if getattr(libro, chiave) != valore:        
                    corrisponde = False               
            if corrisponde:                          
                risultati.append(libro)
        return risultati
    
    def statistiche (self):
            totale = len(self.libri)
            pagine_totali = sum(l.pagine for l in self.libri)
            letti = sum(1 for l in self.libri if l.letto)
            da_leggere = totale - letti
            return {
                "libri totali": totale,
                "pagine totali": pagine_totali,
                "libri letti": letti,
                "libri da leggere" : da_leggere
                
            }
    
    def classifica(self):
        ordinati = sorted(self.libri, key=lambda x: x.pagine, reverse=True)
        for libro in ordinati:
            print(libro)

lib = Libreria("Biblioteca di Edoardo")
lib.aggiungi(Libro("La banalità del male", "Hannah Arendt", 320))
lib.aggiungi(Libro("Fenomenologia della percezione", "Merleau-Ponty", 560, letto=True))
lib.aggiungi(Libro("Il Principe", "Machiavelli", 140))

for r in lib.cerca(autore="Hannah Arendt"):
    print(r)
print(lib.statistiche())
lib.classifica()