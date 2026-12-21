import datetime
import random

def shared_birthday(birthdates):
    seen = set()
    for i in birthdates:
        mmdd = i.partition("-")[-1]
        if mmdd in seen:
            return True
        seen.add(mmdd)
        print(seen)
    return False


def random_birthdates(number):
    newyear = datetime.date(2025 + 4 * random.randint(0, 5), 1, 1)
    return [
        newyear + datetime.timedelta(days=random.randint(0, 364))
        for _ in range(number)
    ]


def estimated_probability_of_shared_birthday(number):
    rounds = 10000 // number
    shared = 0
    for i in range(rounds):
        if shared_birthday(i.strftime("%Y-%m-%d") for i in random_birthdates(number)):
            shared += 1
    return 100 * shared / rounds
