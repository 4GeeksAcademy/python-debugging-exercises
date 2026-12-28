CAUSE = "The key was star instead of stars, and except Exception hid the KeyError and returned 0"


def average_rating(reviews):
    if not reviews:
        return 0
    total = 0
    for review in reviews:
        total += review["stars"]
    return total / len(reviews)


print(average_rating([{"user": "Ana", "stars": 5}, {"user": "Luis", "stars": 4}]))
