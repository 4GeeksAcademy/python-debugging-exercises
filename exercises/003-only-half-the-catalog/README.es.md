# `003` Solo medio catálogo

Una librería calcula el precio final de sus productos. El programa muestra los primeros y se detiene a mitad de la lista.

Antes de arreglar algo, decide si lo que ha pasado es **normal** en esta tienda o un **error**. No es lo mismo: una situación normal necesita una regla, y un error debe notarse.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Corrige `final_price` con las reglas de la tienda:

   - Muchos productos no tienen descuento. Cuestan su precio normal.
   - Todos los productos tienen precio. Si a uno le falta, alguien se equivocó, y el programa debe **seguir deteniéndose** con un `KeyError`.

3. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
Notebook: 8.00
Pen: 1.50
Atlas: 27.00
```

## 💡 Pistas:

+ La última línea del error te dice qué clave estaba buscando. ¿Qué producto estaba calculando?

+ Hay dos formas buenas: `.get()` con un valor por defecto, o `try/except KeyError`. Si usas la segunda, pon una sola línea dentro del `try`.
