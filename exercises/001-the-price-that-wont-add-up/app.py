CAUSE = ""


def order_total(prices):
    total = 0
    for price in prices:
        total += price
    return total


form_answer = "12.50,8.00,4.25"
print(order_total(form_answer.split(",")))
