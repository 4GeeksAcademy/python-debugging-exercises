# `000` Welcome to Python Debugging

We are very excited to have you here! 🎉

In this LearnPack you will receive eight programs that don't work. Your job is not only to make them work: it's to **know why** they failed.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read a traceback, from the last line up |
| `002`, `006` | Bugs without an error: follow the program with the debugger |
| `003-004` | Decide what is normal and what is a mistake |
| `005` | Warnings that nobody reads |
| `007` | An `except` that hides too much |
| `008` | Handle a timeout and log it |

## How to work on each exercise

1. Read the instructions. They tell you what the user sees, not what the cause is.
2. Click **Run** and look at what happens.
3. Before you change anything, write down what you think the cause is. Then check it.
4. Fix `app.py`, and write the cause in the variable `CAUSE`, in one sentence.
5. Click **Test** and iterate until every test passes.

The tests check your code. Your instructor reads your causes.

## How to use the debugger

The debugger stops the program at the line you want, and shows you the value of each variable.

1. Open `app.py` and click to the left of a line number. A red dot appears: it's a **breakpoint**.
2. Press `F5`. If VS Code asks you, choose **Debug this file**.
3. The program stops before it runs that line. Look at the **Variables** panel, or move the mouse over a name.
4. Continue with these buttons:

| Button | Key | What it does |
| ------ | --- | ------------ |
| Continue | `F5` | Goes to the next breakpoint |
| Step Over | `F10` | Runs one line |
| Step Into | `F11` | Enters the function of that line |
| Stop | `Shift+F5` | Ends the program |

> If you change something without knowing the cause, the program may start to work by chance. Then the bug hasn't disappeared: it has moved.

Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to find the bug or to write the code for you. You only need what you have already learned: functions, lists, dictionaries, files, `async`, `try/except` and `logging`.

Click **Next →** in the top right corner when you are ready.
