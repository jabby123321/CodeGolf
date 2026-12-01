def challenge1(s):
    return s[::-1]


def challenge2(s):
    return sum([s.lower().count("a"), s.lower().count("e"), s.lower().count("i"), s.lower().count("o"), s.lower().count("u")])


def challenge3(n):
    _sum,product = 0,1
    for c in str(n):
        product *= int(c)
        _sum += int(c)
    return _sum,product


def challenge4(n):
    return "\n".join(["FizzBuzz" if val % 15 == 0 else "Fizz" if val % 3 == 0 else "Buzz" if val % 5 == 0 else str(val) for val in list(range(1, n+1))])


def challenge5(s):
    return [val for val in s.lower() if val.isalpha()] == [val for val in s.lower() if val.isalpha()][::-1]


def challenge6(n):
    return "\n".join(map(lambda t : (" " * (n-t) + "#" * t), range(1, n+1)))
