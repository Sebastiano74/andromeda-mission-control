# Modulo 00 — Riepilogo: Setup e Interprete

Benvenuto a bordo! In questo primo modulo abbiamo preparato la postazione di lavoro e mosso i primi passi con Python. Ecco i concetti fondamentali che abbiamo appreso.

---

## 1. Il REPL vs Il File (Lavagna vs Quaderno)

*   **REPL (Read, Evaluate, Print, Loop):** È la modalità interattiva. Si avvia con `uv run python`. 
    *   **Caratteristica:** È una "memoria volatile". Tutto ciò che scriviamo vive nella RAM. Appena digitiamo `exit()`, Python dimentica tutto.
    *   **A cosa serve:** Perfetto per fare prove veloci, esperimenti e piccoli calcoli.
*   **File `.py`:** È il codice salvato sul disco (es. `main.py` o `esercizio_01.py`).
    *   **Caratteristica:** È persistente. Rimane lì per sempre e può essere eseguito in qualsiasi momento da chiunque.
    *   **A cosa serve:** Per creare veri programmi strutturati. Si esegue con `uv run python nome_file.py`.

**Differenza chiave:** Nel REPL, se scriviamo `2 + 3`, Python stampa subito `5`. In un file, se scriviamo `2 + 3` da solo, Python fa il calcolo ma **lo scarta in silenzio** perché non gli abbiamo detto di mostrarlo.

---

## 2. Il comando `print()`

Per vedere un risultato a schermo da un file, dobbiamo usare la funzione `print()`.
*   `print("Ciao")` stampa la stringa a schermo (senza le virgolette, perché stampa il *valore*, non la rappresentazione).
*   **Il trucco delle virgole:** Se scriviamo `print("La nave", nome)`, Python mette automaticamente uno spazio al posto della virgola.

---

## 3. I Tipi di Dati (Il Data Model)

In Python, ogni cosa è un "oggetto" e ogni oggetto ha un "tipo". Possiamo scoprirlo con la funzione `type()`:

*   `int` (Integer): Numeri interi, es. `10`, `-5`, `120`.
*   `float` (Floating point): Numeri con la virgola decimale, es. `3.14`, `0.85`.
*   `str` (String): Testo racchiuso tra apici singoli `'ciao'` o doppi `"ciao"`.
*   `bool` (Boolean): Valori di verità, es. `True` o `False` (con la prima lettera maiuscola).

---

## 4. Tipizzazione Forte e Casting

Python è **fortemente tipizzato**. Questo significa che non indovina le intenzioni dello sviluppatore. 
Se proviamo a fare `2 + "3"`, otteniamo un `TypeError`: Python si rifiuta di sommare un numero (`int`) a una stringa (`str`).

Per risolvere, dobbiamo fare il **casting** (conversione esplicita):
*   `int("3")` trasforma la stringa `"3"` nel numero intero `3`. Quindi `2 + int("3")` fa `5`.
*   `str(2)` trasforma il numero `2` nella stringa `"2"`. Quindi `str(2) + "3"` non fa `5`, ma concatena il testo e produce `"23"`.

---

## 5. I Commenti

I commenti iniziano con il cancelletto `#`. Python li ignora completamente durante l'esecuzione. Servono agli esseri umani (te stesso o i tuoi colleghi) per spiegare *perché* una riga di codice esiste.

Nei file abbiamo visto anche le **Docstring** (le triple virgolette `"""..."""` subito sotto la definizione di una funzione). Sono simili ai commenti ma, a differenza loro, Python le salva in memoria e le usa per documentare il codice.

---
*Appunti redatti durante il corso Python Core 3.15 - DEEP SIGNAL.*