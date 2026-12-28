CAUSE = "The prices arrive from the form as text, and Python can't add a number and a text"


def order_total(prices):
    total = 0
    for price in prices:
        total += float(price)
    return total


form_answer = "12.50,8.00,4.25"
print(order_total(form_answer.split(",")))
