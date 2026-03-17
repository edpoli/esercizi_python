"""
Esercizio 1: Verifica della Congettura di Goldbach
La congettura di Goldbach afferma che ogni numero intero pari maggiore di 2
può essere scritto come la somma di due numeri primi. Scrivi un programma che chieda
un numero pari n e trovi tutte le coppie di numeri primi la cui somma sia n.
Algoritmo:
Itera con un ciclo un indice i da 2 fino a n/2.
Per ogni i, verifica se sia i che (n - i) sono numeri primi (un numero è primo
se non ha divisori oltre a 1 e se stesso).
Se entrambi sono primi, stampa la coppia.
Esempio I/O:
Input: 28
Output:
5 + 23 = 28
11 + 17 = 28
"""
"""
def is_primo(num):
    if num < 2:
        return False
    for d in range(2, num):
        if num % d == 0:
            return False
    return True

n = int(input("Inserisci un numero pari: "))

if n > 2 and n % 2 == 0:
    for i in range(2, n // 2 + 1):
        if is_primo(i) and is_primo(n - i):
            print(f"{i} + {n - i} = {n}")
"""


"""
Esercizio 2: La Congettura di Collatz (Successione 3n + 1)
Traccia: Data un numero intero positivo n, la sequenza di Collatz viene generata
applicando ripetutamente queste regole: se n è pari, si divide per 2; se n è dispari, si
moltiplica per 3 e si aggiunge 1. La congettura afferma che si arriverà sempre a 1. Il
programma deve calcolare la sequenza, la sua lunghezza e il valore massimo raggiunto
durante il percorso.
Algoritmo:
 1. Usa un ciclo while che continui finché n > 1.
 2. Applica le condizioni: n_successivo = n/2 se n mod 2 = 0, altrimenti
n_next = 3n + 1
 3. Aggiorna un contatore per la lunghezza e una variabile per il valore massimo
ad ogni iterazione.
 Esempio I/O:
 Input: 6
 Output:
 Sequenza: 6, 3, 10, 5, 16, 8, 4, 2, 1
Lunghezza: 9
Valore massimo raggiunto: 16
"""

"""
n = int(input("Inserisci un numero: "))
sequenza = [n]
contatore = 0
valore_Max = n


while (n>1):
    if n%2 == 0:
        n = n//2
    else:
        n = n*3 + 1
    
    sequenza.append(n)
    contatore += 1 
    if n > valore_Max:
        valore_Max = n
print("Sequenza:", ", ".join(str(x) for x in sequenza))
print("Lunghezza:", len(sequenza))
print("Valore massimo raggiunto:", valore_Max)


Esercizio 1 — Numeri di Fibonacci fino a n
L'utente inserisce un numero n. 
Il programma stampa tutti i numeri della sequenza di Fibonacci che non superano n. 
La sequenza parte da 0 e 1,
e ogni numero successivo è la somma dei due precedenti (0, 1, 1, 2, 3, 5, 8, 13...). 
Stampa anche quanti numeri sono stati generati.
Esempio: input 20, output 0, 1, 1, 2, 3, 5, 8, 13 — totale: 8 numeri.

n = int (input("Inserisci un numero: ")) 
sequenza=  [0, 1]
a = 0
b = 1

while True:
    n_succ = a + b
    if n_succ > n:
        break
    else:
        sequenza.append(n_succ)
        a=b
        b=n_succ

totale = len(sequenza)

print("Sequenza:", ", ".join(str(x) for x in sequenza))
print ("totale: ", totale, " numeri")
"""

"""
Esercizio 2 — Numero perfetto
Un numero è "perfetto" se è uguale alla somma dei suoi divisori propri (tutti i divisori  escluso se stesso). 
Ad esempio 6 è perfetto perché 1 + 2 + 3 = 6.
 L'utente inserisce un numero n e il programma dice se è perfetto oppure no, 
 mostrando anche la lista dei divisori trovati.
Esempio: input 28, output Divisori: 1, 2, 4, 7, 14 — Somma: 28 — 28 è un numero perfetto!
"""

"""
n = int (input("Inserisci un numero: "))
lista_divisori = []

for i in range(1, n):
    if n%i == 0:
        lista_divisori.append(i)
somma = 0
for numero in lista_divisori:
    somma += numero

if somma == n: 
    print(f"{n} è un numero perfetto")
    print ("Divisori:", ", ".join(str(x) for x in lista_divisori))
    print (f"La somma è: {somma}")
else:
    print (f"{n} non è perfetto")
"""

"""
Esercizio 3 — Cifre di un numero
L'utente inserisce un numero intero positivo. 
Il programma deve, senza convertire il numero in stringa, 
calcolare quante cifre ha, quale è la cifra più grande, quale la più piccola, e la somma di tutte le cifre. 
Il trucco è usare % 10 per estrarre l'ultima cifra e // 10 per "toglierla".
Esempio: input 3841, output Cifre: 4 — Massima: 8 — Minima: 1 — Somma: 16



n= int(input("Inserisci un numero: "))


contatore= 0
valore_max = 0
valore_min = 9
somma = 0

while n > 0:
    cifra_estratta = n%10
    n= n//10
    somma += cifra_estratta
    contatore += 1 
    
    
    if cifra_estratta > valore_max:
        valore_max = cifra_estratta
    if cifra_estratta < valore_min:
        valore_min = cifra_estratta
         

print(f"La somma delle cifre è: {somma}")
print (f"La cifra massima è: {valore_max}")
print (f"La cifra minima è: {valore_min}")
print(f"Le cifre sono: {contatore}") 

"""

"""
Esercizio 1: Validatore di Quadrati Magici ● 
Traccia: Un quadrato magico è una matrice quadrata N x N (rappresentata come una lista di liste)
 in cui la somma dei numeri di ogni riga, di ogni colonna e delle due diagonali è sempre la stessa. 
Scrivi un programma che verifichi se una matrice data è un quadrato magico.
 ● Algoritmo: 
 ○ Calcola la "costante magica" usando la prima riga come riferimento. 
 ○ Usa i cicli per sommare gli elementi di ogni riga e confrontarli con la costante. 
 ○ Fai lo stesso per le colonne (fissando l'indice della colonna e iterando sulle righe). 
 ○ Calcola la somma delle due diagonali: la principale (dove l'indice di riga è uguale a quello di colonna i=j) 
 e la secondaria (dove la somma degli indici è uguale a N-1). 
 ● Esempio I/O: 
 ○ Input: [[8, 1, 6], [3, 5, 7], [4, 9, 2]] 
 ○ Output: "La matrice è un quadrato magico (costante: 15)" 
 ○ Input: [[1, 2], [3, 4]] 
 ○ Output: "La matrice non è un quadrato magico"
"""
        

matrice = [[8, 1, 6],
           [3, 5, 7],
           [4, 9, 2]]
costante = sum(matrice[0])
is_magico = True

for riga in matrice:
    if sum(riga) != costante:
        is_magico= False

for j in range(len(matrice)):
    somma = 0
    for i in range(len(matrice)):
        somma += matrice[i][j]
    if somma != costante:
        is_magico = False

somma = 0
for i in range(len(matrice)):
    somma += matrice[i][i]
if somma != costante:
        is_magico = False

somma = 0
for i in range(len(matrice)):
    somma += matrice[len(matrice) - 1 - i][i]
if somma != costante:
    is_magico = False

if is_magico:
    print(f"La matrice è un quadrato magico (costante: {costante})")
else:
    print("La matrice non è un quadrato magico")