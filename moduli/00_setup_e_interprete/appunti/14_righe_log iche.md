# 14 — Righe Fisiche e Righe Logiche

## Definizioni
*   **Riga fisica (physical line):** Una sequenza di caratteri che termina con un a-capo nel file (quello che vedi nell'editor premendo Invio).
*   **Riga logica (logical line):** Un'unità di codice riconosciuta da Python, costruita a partire da una o più righe fisiche.

## Quando non coincidono?
Nella maggior parte dei casi 1 riga fisica = 1 riga logica. Ma una riga logica può estendersi su più righe fisiche in due modi:

1.  **Continuazione implicita (consigliata):** Usando parentesi `()`, `[]` o `{}`. Python capisce automaticamente che l'istruzione continua finché la parentesi non viene chiusa.
    ```python
    print(
        "Testo su più righe fisiche",
        "ma una sola riga logica"
    )
    ```
2.  **Continuazione esplicita:** Usando il carattere backslash `\` alla fine della riga fisica. Unisce esplicitamente la riga successiva.

## Perché è importante?
Spezzare le righe lunghe rende il codice più leggibile (rispetta il limite di 79 caratteri suggerito dalla PEP 8). Inoltre, la continuazione implicita è più sicura: se si sbaglia un backslash `\`, si genera un `SyntaxError`.

👉 **[Vai all'esercizio pratico 14](../esercizi/esercizio_14.py)**