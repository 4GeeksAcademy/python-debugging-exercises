# `008` One Shop Closes the Mall

A shopping mall asks all its shops for the sales of the day. Tonight, one of them has a very slow connection, and because of it there is no report for anybody.

A slow connection is not a mistake in your code. It will happen again, so the program must know what to do, and must leave a record of it.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Fix `ask_shop`. If a shop doesn't answer in time, it returns its name and `: no answer`, and the others are not lost.

3. When that happens, also log it with `logger.warning`. The message must have the name of the shop.

4. Catch only `TimeoutError`. Don't change `call_shop`.

5. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
WARNING Toys didn't answer in time
['Books: 320', 'Toys: no answer', 'Shoes: 410']
```

## 💡 Hints:

+ The error appears in `ask_shop`, but the traceback has many more lines. Look for the ones of `app.py`.

+ `logger.warning("%s didn't answer in time", name)` puts the name in the place of `%s`.

+ The warning can appear after the list: the terminal receives them by two different ways.
