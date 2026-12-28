<!-- hide -->

# 🐍 Depuración en Python en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-debugging-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-debugging-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos de Python

Ocho programas que no funcionan. Averigua por qué con el traceback, el depurador y los logs, corrígelos y decide qué errores debe manejar tu código.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer un traceback, de la última línea hacia arriba |
| `002`, `006` | Bugs sin error: seguir el programa con el depurador |
| `003-004` | Decidir qué es normal y qué es un error |
| `005` | Avisos que nadie lee |
| `007` | Un `except` que esconde demasiado |
| `008` | Manejar un timeout y registrarlo |

- **Dificultad:** intermedia
- **Duración:** unas 4 horas
- **Antes de empezar:** necesitas funciones, listas, diccionarios, archivos, `async` y `await`, y un primer contacto con `try/except` y `logging`.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-debugging-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-debugging-exercises.git
cd python-debugging-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el programa roto. Lo corriges aquí.
3. `settings.json`, solo en el ejercicio `004`: los datos del programa.
4. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Sigue practicando

- [Testing en Python](https://github.com/4GeeksAcademy/python-testing-exercises/blob/main/README.es.md): escribe los tests que encuentran estos bugs antes que tus usuarios.
- [Programación asíncrona en Python](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.es.md): para repasar `await` y los timeouts.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-debugging-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-debugging-exercises/issues/new).
