CAUSE = ""


def average_rating(reviews):
    try:
        total = 0
        for review in reviews:
            total += review["star"]
        return total / len(reviews)
    except Exception:
        return 0


print(average_rating([{"user": "Ana", "stars": 5}, {"user": "Luis", "stars": 4}]))
