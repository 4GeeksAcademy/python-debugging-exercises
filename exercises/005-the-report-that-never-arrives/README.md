# `005` The Report That Never Arrives

Every night, a program saves the report of a hotel in an archive. It says `Report saved`, and it ends without stopping. But in the morning, the archive is empty.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Read **everything** that appears in the terminal, not only the last line.

3. Fix `close_day`, so the report is in the archive when it ends. Don't change `save_report`.

4. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
Report saved
Reports in the archive: 1
```

## 💡 Hints:

+ A warning is not an error, so the program continues. But it's telling you something important.

+ Put a breakpoint inside `save_report` and press `F5`. Does the program stop there?
