# `006` The Survivor

A supermarket deletes the expired coupons every night. Today is day 10, and yet a customer paid with a coupon that expired on day 4.

The strange thing is that the program deletes almost all of them. Only some survive.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Find out what the survivors have in common. Change the order of the coupons and run it again.

3. Fix `remove_expired`. It returns a list with the coupons that haven't expired, in the same order. A coupon is still valid on the day that it expires.

4. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
['BREAD', 'MILK']
```

## 💡 Hints:

+ Put a breakpoint on the `if`. In each step, look at `coupon` and at the complete list `coupons`. Which coupon does the loop never look at?

+ It's easier to keep what you want than to delete what you don't want.
