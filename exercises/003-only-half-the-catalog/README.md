# `003` Only Half the Catalog

A bookstore calculates the final price of its products. The program shows the first ones, and then it stops in the middle of the list.

Before you fix something, decide if what happened is **normal** in this store or a **mistake**. It isn't the same: a normal situation needs a rule, and a mistake should be noticed.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Fix `final_price` with the rules of the store:

   - Many products have no discount. They cost their normal price.
   - All the products have a price. If one doesn't, somebody made a mistake, and the program must **still stop** with a `KeyError`.

3. Write in `CAUSE`, in one sentence, why it failed. Explain the cause, not the change that you made.

## 📎 Expected result:

```text
Notebook: 8.00
Pen: 1.50
Atlas: 27.00
```

## 💡 Hints:

+ The last line of the error tells you which key it was looking for. Which product was it calculating?

+ There are two good ways: `.get()` with a value by default, or `try/except KeyError`. If you use the second one, put only one line inside the `try`.
