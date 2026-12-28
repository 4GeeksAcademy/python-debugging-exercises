# `000` Te damos la bienvenida a Depuración en Python

¡Nos entusiasma mucho tenerte aquí! 🎉

En este LearnPack vas a recibir ocho programas que no funcionan. Tu trabajo no es solo hacer que funcionen: es **saber por qué** fallaban.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer un traceback, de la última línea hacia arriba |
| `002`, `006` | Bugs sin error: seguir el programa con el depurador |
| `003-004` | Decidir qué es normal y qué es un error |
| `005` | Avisos que nadie lee |
| `007` | Un `except` que esconde demasiado |
| `008` | Manejar un timeout y registrarlo |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones. Te dicen lo que ve el usuario, no cuál es la causa.
2. Haz clic en **Run** y mira lo que ocurre.
3. Antes de cambiar nada, apunta cuál crees que es la causa. Después compruébalo.
4. Corrige `app.py` y escribe la causa en la variable `CAUSE`, en una frase.
5. Haz clic en **Test** y repite hasta que pasen todos los tests.

Los tests comprueban tu código. Tus causas las lee tu instructor o instructora.

## Cómo usar el depurador

El depurador detiene el programa en la línea que quieras y te muestra el valor de cada variable.

1. Abre `app.py` y haz clic a la izquierda de un número de línea. Aparece un punto rojo: es un **breakpoint**.
2. Pulsa `F5`. Si VS Code te pregunta, elige **Debug this file**.
3. El programa se detiene antes de ejecutar esa línea. Mira el panel **Variables** o pasa el ratón por encima de un nombre.
4. Continúa con estos botones:

| Botón | Tecla | Qué hace |
| ----- | ----- | -------- |
| Continue | `F5` | Va al siguiente breakpoint |
| Step Over | `F10` | Ejecuta una línea |
| Step Into | `F11` | Entra en la función de esa línea |
| Stop | `Shift+F5` | Termina el programa |

> Si cambias algo sin saber la causa, puede que el programa empiece a funcionar por casualidad. Entonces el bug no ha desaparecido: se ha movido.

Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que encuentre el bug ni que escriba el código por ti. Solo necesitas lo que ya aprendiste: funciones, listas, diccionarios, archivos, `async`, `try/except` y `logging`.

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
