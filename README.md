<!-- hide -->

# 🐍 Python Debugging at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-debugging-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-debugging-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded Python exercises

Eight programs that don't work. Find out why with the traceback, the debugger and the logs, fix them, and decide which errors your code should handle.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read a traceback, from the last line up |
| `002`, `006` | Bugs without an error: follow the program with the debugger |
| `003-004` | Decide what is normal and what is a mistake |
| `005` | Warnings that nobody reads |
| `007` | An `except` that hides too much |
| `008` | Handle a timeout and log it |

- **Difficulty:** intermediate
- **Duration:** about 4 hours
- **Before you start:** you need functions, lists, dictionaries, files, `async` and `await`, and a first look at `try/except` and `logging`.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-debugging-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-debugging-exercises.git
cd python-debugging-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the broken program. You fix it here.
3. `settings.json`, only in exercise `004`: the data of the program.
4. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Keep practicing

- [Python Testing](https://github.com/4GeeksAcademy/python-testing-exercises/blob/main/README.md): write the tests that find these bugs before your users do.
- [Python Async Programming](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.md): to review `await` and timeouts.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-debugging-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-debugging-exercises/issues/new).
