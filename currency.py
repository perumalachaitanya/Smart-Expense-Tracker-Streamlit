rates = {
    "INR": 1,
    "USD": 83,
    "EUR": 90
}


def convert_to_inr(amount, currency):

    return amount * rates[currency]