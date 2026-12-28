# `007` Everything Is Fine

An app shows the average rating of each restaurant. Since the last change, all of them have 0 stars. The owners are furious, and the program insists that everything is fine: there is no error and no warning.

Somebody wrote this code so that it would never fail. That is exactly the problem.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Make the hidden error visible, and read it.

3. Fix `average_rating` with these rules:

   - It returns the average of the stars.
   - A new restaurant has no reviews yet. That is normal: it returns `0`.
   - A review without stars is damaged data. Don't hide it: the program must stop with a `KeyError`.

4. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
4.5
```

## 💡 Hints:

+ Delete the `try` and the `except` for a moment, and click **Run**.

+ You don't need `try` to check if a list is empty.
