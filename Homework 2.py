#1

import math

a = int(input("შეიყვანეთ პირველი კათეტის სიგრძე (მთელი დადებითი რიცხვი): "))
b = int(input("შეიყვანეთ მეორე კათეტის სიგრძე (მთელი დადებითი რიცხვი): "))

if a <= 0 or b <= 0:
    print("კათეტების სიგრძე უნდა იყოს დადებითი რიცხვი.")
else:
    hypotenuse = math.sqrt(a**2 + b**2)
    area = (a * b) / 2

    print(f"ჰიპოთენუზის სიგრძე: {hypotenuse:.2f}")
    print(f"სამკუთხედის ფართობი: {area:.2f}")





#2

total_seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))

if total_seconds < 0:
    print("წამების რაოდენობა არ შეიძლება იყოს უარყოფითი.")
else:
    hours = total_seconds // 3600
    remaining_seconds = total_seconds % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    print(f"{total_seconds} წამი არის {hours} საათი, {minutes} წუთი, {seconds} წამი")