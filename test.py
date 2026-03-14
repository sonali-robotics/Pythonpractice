'''rint("hi")
marks = int(input("enter marks:"))
if marks < 0:
    print("invalid marks")
elif marks >= 90:
    print("grade A")
elif marks >= 75:
    print("grade B")
elif marks >= 50:
    print("grade pass")
else:15
    print("fail")
num = int(input("Enter a number: "))

if num % 5 == 0 and num % 3 == 0:
    print("FizzBuzz")

elif num % 5 == 0:
    print("Fizz")

elif num % 3 == 0:
    print("Buzz")

else:
    print(num)
    Challenge: Number Guess Checker

Program banao:

👉 Computer ka secret number = 7

User number enter kare:

same number → "Correct Guess"

chota number → "Too Low"

bada number → "Too High"

💡 Hint (Start Structure)
secret = 7
num = int(input("Enter number: "))

# yaha conditions likho
secret = 7
num = int(input("Enter number: "))
if num == 7:
    print("Correct Guess")
elif num < 7:
    print("Too Low")   
elif num > 7:
    print("Too High")
else:
    print("invlde")
secret = 7
num = int(input("Enter number: "))

if num == secret:
    print("Correct Guess")
elif num < secret:
    print("Too Low")
else:
    print("Too High")'''

num = int(input("Enter frist number: "))
num_1 = int(input("Enter secdenr number: "))
num_2 = int(input("Enter thard number: "))
if num == 0:
    print("zero")
elif num <= 0:
    print("small")   
elif num >= 0:
    print(" High")
else:
    print("invlde")

