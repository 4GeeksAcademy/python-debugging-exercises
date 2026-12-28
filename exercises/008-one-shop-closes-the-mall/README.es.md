# `008` Una tienda cierra el centro comercial

Un centro comercial pide a todas sus tiendas las ventas del día. Esta noche, una de ellas tiene una conexión muy lenta y, por su culpa, no hay informe para nadie.

Una conexión lenta no es un error de tu código. Volverá a pasar, así que el programa debe saber qué hacer y dejar constancia de ello.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Corrige `ask_shop`. Si una tienda no responde a tiempo, retorna su nombre y `: no answer`, y las demás no se pierden.

3. Cuando ocurra, regístralo también con `logger.warning`. El mensaje debe tener el nombre de la tienda.

4. Captura solo `TimeoutError`. No cambies `call_shop`.

5. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
WARNING Toys didn't answer in time
['Books: 320', 'Toys: no answer', 'Shoes: 410']
```

## 💡 Pistas:

+ El error aparece en `ask_shop`, pero el traceback tiene muchas más líneas. Busca las de `app.py`.

+ `logger.warning("%s didn't answer in time", name)` pone el nombre en el lugar de `%s`.

+ Puede que el aviso aparezca después de la lista: la terminal los recibe por dos caminos distintos.
