# Sprint 2 Code (Improved)

def convert_to_dollars(sentence):
    coin_values = {
        "penny": 0.01,
        "pennies": 0.01,
        "nickel": 0.05,
        "nickels": 0.05,
        "dime": 0.10,
        "dimes": 0.10,
        "quarter": 0.25,
        "quarters": 0.25
    }

    sentence = sentence.lower()
    parts = sentence.split(" and ")
    total = 0

    for part in parts:
        words = part.split()

        try:
            number = int(words[0])
            coin = words[1]

            if coin in coin_values:
                total += number * coin_values[coin]
            else:
                print(f"Invalid coin type: {coin}")
                return None

        except:
            print("Invalid input format")
            return None

    return round(total, 2)


user_input = input("Enter coin sentence: ")
result = convert_to_dollars(user_input)

if result is not None:
    print(f"Total in dollars: {result:.2f}")