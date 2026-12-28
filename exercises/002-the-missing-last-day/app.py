CAUSE = ""

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def best_day(sales):
    best = 0
    for position in range(1, len(sales) - 1):
        if sales[position] > sales[best]:
            best = position
    return DAYS[best]


print(best_day([120, 90, 150, 80, 95, 210, 300]))
