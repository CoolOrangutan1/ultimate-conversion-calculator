def num_check(question):
    error = "Please enter a number that is more than zero"

    while True:

        # Ask user for number / exit code
        response = input(question).lower()
        if response == "xxx":
            return "xxx"

        try:

            # ask user to enter a number
            response = float(response)

            # checks number is more than 0
            if response > 0:
                return response

            # outputs error if input is invalid
            else:
                print(error)
                print()

        except ValueError:
            print(error)

def distance():
    distance_dict = {
        "mm": 1000,
        "cm": 100,
        "m": 1,
        "km": .001
    }

    # Get amount and units (assume they are valid)
    amount = float(num_check("how much? "))
    from_unit = input("From Unit? ")
    to_unit = input("To Unit? ")

    # Multiply to get our standard value...
    multiply_by = distance_dict[to_unit]
    standard = amount * multiply_by

    # Divide to get our desired value
    divide_by = distance_dict[from_unit]
    answer = standard / divide_by

    print(f"There is {answer} {to_unit} in {amount} {from_unit}\n")

def mass():
    mass_dict = {
        "mg": 1000000000,
        "g": 1000000,
        "kg": 1000,
        "t": 1
    }

    # Get amount and units (assume they are valid)
    amount = float(num_check("how much? "))
    from_unit = input("From Unit? ")
    to_unit = input("To Unit? ")

    # Multiply to get our standard value...
    multiply_by = mass_dict[to_unit]
    standard = amount * multiply_by

    # Divide to get our desired value
    divide_by = mass_dict[from_unit]
    answer = standard / divide_by

    print(f"There is {answer} {to_unit} in {amount} {from_unit}\n")

def time():
    time_dict = {
        "ms": 3600 * 1000,
        "s": 3600,
        "min": 60,
        "h": 1,
        "d": 1 / 24,
        "month": 1 / 168,
        "y": 1 / (24 * 365 + 6 + 9 / 60) # it accounts for leap years ☺
    }

    # Get amount and units (assume they are valid)
    amount = float(num_check("how much? "))
    from_unit = input("From Unit? ")
    to_unit = input("To Unit? ")

    # Multiply to get our standard value...
    multiply_by = time_dict[to_unit]
    standard = amount * multiply_by

    # Divide to get our desired value
    divide_by = time_dict[from_unit]
    answer = standard / divide_by

    print(f"There is {answer} {to_unit} in {amount} {from_unit}\n")

def volume():
    volume_dict = {
        "ml": 1000000000,
        "l": 1000000,
        "kl": 1000,
        "ML": 1
    }

    # Get amount and units (assume they are valid)
    amount = float(num_check("how much? "))
    from_unit = input("From Unit? ")
    to_unit = input("To Unit? ")

    # Multiply to get our standard value...
    multiply_by = volume_dict[to_unit]
    standard = amount * multiply_by

    # Divide to get our desired value
    divide_by = volume_dict[from_unit]
    answer = standard / divide_by

    print(f"there is {answer} {to_unit} in {amount} {from_unit}\n")

while True:
    units = input("\ntype 'help' to see instructions/help (obviously) or 'stop' to quit\nWhat are you converting? (distance, mass, time, volume): ")

    if units == "distance":
        print()
        distance()
    elif units == "mass":
        print()
        mass()
    elif units == "time":
        print()
        time()
    elif units == "volume":
        print()
        volume()
    elif units == "help":
        print("\nthese are the accepted units for each\ndistance: mm, cm, m, km\nmass: mg, g, kg, t\ntime: ms, s, min, h, d, month, y\nvolume: ml, ml, kl, ML\n")
    elif units == "stop":
        break
    else:
        print("\nEnter a valid unit type")

# 𐑑𐑫𐑙 𐑑𐑫𐑙 𐑑𐑫𐑙 𐑕𐑩𐑣𐑫𐑮
