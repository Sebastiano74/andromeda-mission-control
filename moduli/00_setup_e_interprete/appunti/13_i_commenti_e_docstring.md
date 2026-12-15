# 13 — I Commenti

## Cosa sono
Un commento è un testo nel codice sorgente che serve agli **esseri umani** che leggono il programma, ma che viene **completamente ignorato** dall'interprete Python.

- Inizia con il cancelletto `#` (hash).
- Prosegue fino alla fine della riga fisica.
- Non produce valori e non viene eseguito.

## Commenti in linea e trappole
- Si può commentare anche a fine riga dopo il codice: `x = 10  # nota`.
- **Attenzione:** se il `#` si trova **dentro le virgolette** di una stringa, NON è un commento, ma fa parte del testo stampato:
  `print("Settore #1 online")  # questo sì che è un commento`

## Buone pratiche
Un buon commento spiega **perché** una riga esiste o perché è stata presa una decisione. Non deve ripetere l'ovvio (es. evitare `x = x + 1  # incrementa x`).

👉 **[Vai all'esercizio pratico 13](../esercizi/esercizio_13.py)**
