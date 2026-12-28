# `006` El superviviente

Un supermercado borra cada noche los cupones caducados. Hoy es el día 10 y, sin embargo, un cliente pagó con un cupón que caducó el día 4.

Lo raro es que el programa borra casi todos. Solo sobreviven algunos.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Averigua qué tienen en común los supervivientes. Cambia el orden de los cupones y ejecútalo otra vez.

3. Corrige `remove_expired`. Retorna una lista con los cupones que no han caducado, en el mismo orden. Un cupón todavía vale el día en que caduca.

4. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
['BREAD', 'MILK']
```

## 💡 Pistas:

+ Pon un breakpoint en el `if`. En cada paso, mira `coupon` y la lista completa `coupons`. ¿Qué cupón no llega a mirar el bucle?

+ Es más fácil quedarte con lo que quieres que borrar lo que no quieres.
