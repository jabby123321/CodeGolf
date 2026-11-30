def challenge1(s):
  output = ""

  for i in range(len(s)-1, -1, -1):
    output += s[i]

  return output


def challenge2(s):
  vowels, count = ['a', 'e', 'i', 'o', 'u'], 0

  for c in s:
    if c in vowels:
      count += 1

  return count


def challenge3(n):
  sum,product = 0,1

  for c in str(n):
    sum += int(c)
    product *= int(c)

  return sum,product


def challenge4(n):
  output="\n"

  for i in range(1,n+1):
    if i % 3 == 0:
      output += "Fizz"
    if i % 5 == 0:
      output += "Buzz"
    if output[-1] == '\n':
      output += str(i)
    output += '\n'

  return output.strip()


def challenge5(s):
  for i in range(0, len(s)//2):
    if s[i].lower() != s[-(i+1)].lower():
      break
  else:
    return True
  
  return False


def challenge6(n):
  output = ""

  for i in range(1, n+1):
    output += (" " * (n-i)) + ("*" * i) + "\n"

  return output[:-1]


def challenge7(s):
  output, seen = "", set()

  for c in s:
    if not c.isalpha():
      output += c
    elif not c.lower() in seen:
      seen.add(c.lower())
      output += c

  return output


def challenge8(n):
  output = [0,1]

  for i in range(2,n):
    output.append(output[-1] + output[-2])

  return output[0:n]


def challenge9(s):
  output, alphabet = "", "abcdefghijklmnopqrstuvwxyz"

  for c in s:
    if not c.isalpha():
      output += c
      continue
    
    letter = alphabet[(alphabet.index(c.lower()) + 13) % 26]
    if c.isupper():
      output += letter.capitalize()
      continue
    output += letter

  return output


def challenge10(n):
  primes = []

  for i in range(2, n+1):
    for p in primes:
      if i % p == 0:
        break
    else:
      primes.append(i)
  
  return primes


def challenge11(n):
  row = [1]

  for i in range(n - 1):
    next_row = [1]
    for j in range(len(row) - 1):
      next_row.append(row[j] + row[j + 1])
    next_row.append(1)
    row = next_row

  return row


def challenge12(s1, s2):
  letters1, letters2 = letters = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0), dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)

  def calculate(s, dic):
    for c in s:
      if c.lower() in dic.keys():
        dic[c.lower()] += 1

  calculate(s1, letters1)
  calculate(s2, letters2)

  return letters1 == letters2


def challenge13(n):
  b = bin(n)
  return b.count('1')


def challenge14(s):
  output, alphabet = list(), "abcdefghijklmnopqrstuvwxyz"
  for c in s:
    if c.isalpha():
      output.append(alphabet.index(c.lower()) + 1)
  return output


def challenge15(lst, n):
  output = list()

  for i in range(0, len(lst)):
    output.append(lst[(i+n) % len(lst)])
  
  return output


def challenge16(n):
  digits = list(map(int, list(str(n))))

  while len(digits) > 1:
    n = sum(digits)
    digits = list(map(int, list(str(n))))
    print(digits)
  
  return digits[0]


def challenge17(lst):
  lowest,highest= lst[0], lst[0]
  
  for n in lst:
    if n < lowest:
      lowest = n
    if n > highest:
      highest = n
  
  return highest - lowest


def challenge18(s1, s2):
    wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    if s1 == s2:
        return 0
    if wins[s1] == s2:
        return 1
    return 2