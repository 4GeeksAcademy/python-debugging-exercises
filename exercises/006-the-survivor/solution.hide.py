CAUSE = "When the loop removes a coupon, the next one moves to its place and the loop skips it"


def remove_expired(coupons, today):
    return [coupon for coupon in coupons if coupon["expires"] >= today]


coupons = [
    {"code": "BREAD", "expires": 15},
    {"code": "FRUIT", "expires": 3},
    {"code": "PASTA", "expires": 4},
    {"code": "MILK", "expires": 10},
]
print([coupon["code"] for coupon in remove_expired(coupons, 10)])
