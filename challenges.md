
# Code Golf

Welcome to the computer society code golf challenge night.
Below is a set of 18 challenges or "holes".
It is recommended that your solution uses python.
Your aim is to pass all the unit tests in tests/ for the respective challenges in as few lines as possible.

The par score is based on the lines which it took me to write them in python without making extreme efforts to optimise the line count.

Par score examples will be added to par.py after the session

__Please create solutions in a file called solutions.py__

## Rules

1. Whitespace and comment lines do not contribute towards line count
2. Newlines characters and semicolons both count as new lines. Concatenating statements typically separated onto separate lines does not reduce line count and will be judged as separate lines
3. Points may be added for poor practices or deductions awarded for good practice
4. Lowest scores win

### example edge cases

The following are permitted and count as one line remember readability is important and whitespace will not be punished if not neccecarry
```
# Using multiple nested functions
func1(func2(object))

# multiple concatenated functions
mystring.toLower().strip()

# definition of objects
mydict = { 
    "english" : "Hello",
    "french"  : "Bonjour"
}

#use of comments and whitespace

#this is a comment the above whitespace wont count toward the overall linecount
```

The following are not permitted and will contribute to overall line count
```
# Use of unnecessary semicolons to avoid newlines
print("line one"); print("line two")
```

## Challenges

### Challenge 1 - Reverse String

__par 4__

Write a function which takes a string, reverses all charecters and outputs the reversed string e.g `challenge1("abc")` returns `"cba"`

### Challenge 2 - Vowel Hunter

__par 5__

Write a function which takes a string and counts all the vowels in it. e.g. `challenge2("abcdE")` returns `2`

### Challenge 3 - Digit Maths

__par 5__

Write a function which takes a positive integer and returns the sum and product of all of its digits in a tuple `(sum, product)` for instance `challenge3(42)` returns `(6,8)`

### Challenge 4 - FizzBuzz

__par 10__

In the game of FizzBuzz players take it in turns to count upwards, any time the player would say a multiple of 3 the player says "Fizz" instead when the player would say a multiple of five the player would say "Buzz" instead if the number is a multiple of both 3 and 5 then the player says "FizzBuzz". A trailing newline is not permitted.

Write a function which takes argument 'n' and returns the first 'n' turns of FizzBuzz on seperate lines. For example `challenge4(15)` would return
```
"1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz"
```

### Challenge 5 - Palindrome Detector

__par 6__

A palindrome is a word which when reversed is the same backwards as it is forwards for instance "hannah", "racecar", or "oxo"

Write a function which takes a string and returns True if the input string is palindromic or False if it is not e.g `challenge5("racecar") -> True` or `challenge5("YorkStJohn") -> False` the string will always be one word but may be capitalised, the logic of your function should be case insensitive

### Challenge 6 - Staircase

__par 4__

Write a function which creates a right-aligned staircase of '#' symbols of steps n.  there should be no trailing newline
e.g. `challenge6(5)`
```
    #
   ##
  ###
 ####
#####
```

### Challenge 7 - Duplicate removal

__par 8__

Write a function which takes a string and removes all duplicate letters from the string while preserving their order and capitalisation

e.g `challenge7("hello worLd")` returns `"helo wrd"`

e.g `challenge7("quIck brown fox")` returns `"quIck brown fx"`

### Challenge 8 - Fibonacci

__par 4__

Write a function which returns the first 'n' numbers of the fibonacci sequence where `n(0) = 0`, `n(1) = 1` inputs of n will always be positive integers greater than or equel to zero

e.g `challenge8(0)` returns `[]`

e.g `challenge8(1)` returns `[0]`

e.g `challenge8(2)` returns `[0, 1]`

e.g `challenge8(3)` returns `[0, 1, 1]`

e.g `challenge8(4)` returns `[0, 1, 1, 2]`

### Challenge 9 - Rot13

__par 11__

Implement Rot13 encryption preserving case, capitalisation, punctuation and spaces. Rot 13 is when a cesar shift of 13 is applied to a string, thereby the same shift can be used to reverse the cypher. Letters will all be English.

e.g `challenge9("aBc DeF!")` returns `"nOp QrS!"`

### Challenge 10 - Prime Numbers

__par 8__

Implement a function which returns all the prime numbers less than or equal to input n

e.g `challenge10(19)` returns `[2, 3, 5, 7, 11, 13, 17, 19]`

e.g `challenge10(20)` returns `[2, 3, 5, 7, 11, 13, 17, 19]`


### Challenge 11 - Pascals Triangle

__par 8__

Implement a function which returns the nth line of pascals triangle where n is integer greater than or equel to 1

e.g `challenge11(1)` returns `[1]`

e.g `challenge11(2)` returns `[1, 1]`

e.g `challenge11(3)` returns `[1, 2, 1]`

e.g `challenge11(4)` returns `[1, 3, 3, 1]`
`
e.g `challenge11(5)` returns `[1, 4, 6, 4, 1]`

### Challenge 12 - Anagram Detector

__par 8__

Implement a function which takes two strings, considering only the letters (case insensitive) not symbols or spaces return true if the strings are anagrams of one another or false if not. Letters will all be English.

e.g `challenge12("abc", "acb")` returns `True`

e.g `challenge12("abcd", "acb")` returns `False`

e.g `challenge12("Dormitory", "Dirty Room")` returns `True`

### Challenge 13 - Binary Ones Calculator

__par 2__

Implement a function which takes an integer. It then converts the number into its binary representation. Then returns the number of ones into the binary representation of the number.

For instance '42' converts to '101010' therefore the function should return '3'

### Challenge 14 - Alphabet position

__par 5__

Implement a function which takes a string for each letter in the input string return the alphabetical position (eg a->1 b->2 c->3 etc) as a list. Letters will all be English.

e.g `challenge14("abc")` returns `[1, 2, 3]`

e.g `challenge14("D0g")` returns `[4, 7]`

e.g `challenge14("!!!")` returns `[]`

### Challenge 15 - List rotation

__par 4__

Implement a function which takes a list and a integer (positive or negative) then shift the list left by that amount.

e.g `challenge15([1, 2, 3, 4], 2)` returns `[3, 4, 1, 2]`

e.g `challenge15([1, 2, 3, 4], -1)` returns `[4, 1, 2, 3]`

### Challenge 16 - Digital root

__par 5__

Implement a function which sums the digits of the number until only one digit remains. For instance '9877' -> "9+8+7+7 = 31" -> "3+1 = 4" therefore the digital root of 9877 is 4

e.g `challenge16(12)` returns `3`

e.g `challenge16(123)` returns `6`

### Challenge 17 - Range Finder

__par 7__

Implement a function which takes a list of one or more integers, calculate the range of the data.

e.g `challenge17([1, 3, 5])` returns `4`

e.g `challenge17([2, -3, 11])` returns `14`

### Challenge 18 - Rock paper scissors

__par 6__

Take two arguments as input each one will be a string either "rock", "paper" or "scissors". If argument 1 beats argument 2 return 1. If argument 2 beats argument 1 return 2 if the result is a draw return 0.

e.g. `challenge18("rock", "scissors")` returns `1`

e.g. `challenge18("rock", "paper")` returns `2`

e.g. `challenge18("scissors", "scissors")` returns `0`
