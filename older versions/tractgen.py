import random


def gen_number(numberootlength, poweroften):
    """
    arvu tekitamine, "numberoot" on arvu tüvi
    """
    lowerlimit = int((10 ** (numberootlength - 1)))
    upperlimit = (int((10 ** int(numberootlength)) - 1))
    numberoot = random.randint(lowerlimit, upperlimit)
    number = round(numberoot * (10 ** poweroften), 1)
    return number


def gen_tr_action():
    names = ['Alpha', 'Bravo', 'Charlie', 'Delta', 'Echo', 'Foxtrot', 'Golf', 'Hotel', 'India', 'Juliett', 'Kilo', 'Lima', 'Mike', 'November', 'Oscar', 'Papa', 'Quebec', 'Romeo', 'Sierra', 'Tango', 'Uniform', 'Victor', 'Whiskey', 'X-ray', 'Yankee', 'Zulu']
    name1 = random.choice(names)
    name2 = random.choice(names)
    transaction = f"{name1} sends {name2} {gen_number(random.randint(2, 3), -1)} PearlCoin"
    return transaction
    pass