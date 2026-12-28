# `004` It Works on My Computer

Leo's program reads the settings of a game from `settings.json`. When he runs it, it works. When his friends run it, it doesn't.

There are **two** things to solve here: a mistake in the program, and a normal situation that nobody thought about.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. The file **is there**, next to `app.py`. Find out why the program doesn't see it, and fix it. It must work from any folder.

3. The first time that somebody plays, the file doesn't exist yet. If `load_settings` receives the path of a file that doesn't exist, it returns `DEFAULTS`.

4. If the file exists but its content is broken, don't hide it: the program must still stop with its error.

5. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
{'player': 'Leo', 'level': 7}
```

## 💡 Hints:

+ `print(Path.cwd())` shows the folder where Python starts to look for the files. Is it the one of `app.py`?

+ `Path(__file__).parent` is always the folder of `app.py`.

+ Catch `FileNotFoundError`, by its name. `except Exception` would also hide a broken file.
