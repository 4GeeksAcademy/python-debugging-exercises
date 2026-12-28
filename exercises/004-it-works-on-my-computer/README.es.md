# `004` En mi ordenador funciona

El programa de Leo lee la configuración de un juego de `settings.json`. Cuando lo ejecuta él, funciona. Cuando lo ejecutan sus amigos, no.

Aquí hay **dos** cosas que resolver: un error del programa y una situación normal en la que nadie pensó.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. El archivo **está ahí**, junto a `app.py`. Averigua por qué el programa no lo ve y corrígelo. Debe funcionar desde cualquier carpeta.

3. La primera vez que alguien juega, el archivo todavía no existe. Si `load_settings` recibe la ruta de un archivo que no existe, retorna `DEFAULTS`.

4. Si el archivo existe pero su contenido está roto, no lo escondas: el programa debe seguir deteniéndose con su error.

5. Escribe en `CAUSE`, en una frase, por qué fallaba. Explica la causa, no el cambio que hiciste.

## 📎 Resultado esperado:

```text
{'player': 'Leo', 'level': 7}
```

## 💡 Pistas:

+ `print(Path.cwd())` muestra la carpeta en la que Python empieza a buscar los archivos. ¿Es la de `app.py`?

+ `Path(__file__).parent` es siempre la carpeta de `app.py`.

+ Captura `FileNotFoundError`, por su nombre. `except Exception` también escondería un archivo roto.
