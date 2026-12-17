# Esercizio 01 - Una riga fisica, una riga logica
print("Andromeda: sistemi nominali.")

# Esercizio 02 - Continuazione implicita (3 righe fisiche -> 1 riga logica)
print(
    "Analisi sensori: tutto ok"
)

# Esercizio 03 - Più argomenti su più righe fisiche (5 righe -> 1 riga logica)
print(
    "Temperatura:",
    "21.4 °C",
    "|",
    "Pressione: 101 kPa"
)

# Esercizio 04 - Continuazione esplicita con backslash
totale_scudi = 50 + \
               30 + \
               20
print("Totale energia scudi:", totale_scudi)

# Esercizio 05 - Il pericolo del backslash (errore voluto!)
# Togli il cancelletto alla riga sotto per vedere l'errore:
# print("Scudi al 100%." \
# )