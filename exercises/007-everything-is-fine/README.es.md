# `007` Todo va bien

Una app muestra la puntuación media de cada restaurante. Desde el último cambio, todos tienen 0 estrellas. Los dueños están furiosos y el programa insiste en que todo va bien: no hay errores ni avisos.

Alguien escribió este código para que no fallara nunca. Ese es justo el problema.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Haz visible el error escondido y léelo.

3. Corrige `average_rating` con estas reglas:

   - Retorna la media de las estrellas.
   - Un restaurante nuevo todavía no tiene reseñas. Es normal: retorna `0`.
   - Una reseña sin estrellas es un dato dañado. No lo escondas: el programa debe detenerse con un `KeyError`.

4. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
4.5
```

## 💡 Pistas:

+ Quita un momento el `try` y el `except`, y haz clic en **Run**.

+ No necesitas `try` para comprobar si una lista está vacía.
