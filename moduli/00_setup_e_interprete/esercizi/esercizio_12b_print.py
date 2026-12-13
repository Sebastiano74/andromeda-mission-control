# Esercizio A: Il separatore (sep)
# Di default print mette uno spazio. Qui gli diciamo di mettere un trattino.
print("Andromeda", "Terra", "Marte", sep=" - ")

# Esercizio B: La fine della riga (end)
# Di default print va a capo. Qui gli diciamo di mettere uno spazio e basta.
print("Scudi al 100%.", end=" ")
print("Armi cariche.")

# Esercizio C: Le f-string (il tuo tentativo di prima!)
nome = "Andromeda"
velocita = 0.85
# La f-string permette di mettere le variabili direttamente dentro il testo con le graffe
print(f"La nave {nome} viaggia a {velocita} volte la velocità della luce.")