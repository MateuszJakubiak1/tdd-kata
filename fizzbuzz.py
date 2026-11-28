def fizzbuzz(number):
    if number % 3 == 0:
        return str("Fizz")
    elif number % 5 == 0:
        return str("Buzz")
    return str(number)
