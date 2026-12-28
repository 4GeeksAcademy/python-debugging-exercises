# `005` El informe que nunca llega

Cada noche, un programa guarda el informe de un hotel en un archivo. Dice `Report saved` y termina sin detenerse. Pero, por la mañana, el archivo está vacío.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Lee **todo** lo que aparece en la terminal, no solo la última línea.

3. Corrige `close_day` para que el informe esté en el archivo cuando termine. No cambies `save_report`.

4. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
Report saved
Reports in the archive: 1
```

## 💡 Pistas:

+ Un aviso no es un error, así que el programa sigue. Pero te está diciendo algo importante.

+ Pon un breakpoint dentro de `save_report` y pulsa `F5`. ¿El programa se detiene ahí?
