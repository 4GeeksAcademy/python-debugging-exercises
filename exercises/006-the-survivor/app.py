CAUSE = ""


def remove_expired(coupons, today):
    for coupon in coupons:
        if coupon["expires"] < today:
            coupons.remove(coupon)
    return coupons


coupons = [
    {"code": "BREAD", "expires": 15},
    {"code": "FRUIT", "expires": 3},
    {"code": "PASTA", "expires": 4},
    {"code": "MILK", "expires": 10},
]
print([coupon["code"] for coupon in remove_expired(coupons, 10)])
