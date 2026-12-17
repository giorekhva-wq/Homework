#1

sentence = "Python is an interesting programming language"

# 1. სტრინგის სრული სიგრძე
print("სრული სიგრძე:", len(sentence))

# 2. პირველი 10 სიმბოლო
print("პირველი 10 სიმბოლო:", sentence[:10])

# 3. ბოლო 10 სიმბოლო
print("ბოლო 10 სიმბოლო:", sentence[-10:])

# 4. 'interesting'-ის შეცვლა 'powerful'-ით
updated_sentence = sentence.replace("interesting", "powerful")
print("შეცვლილი ტექსტი:", updated_sentence)

# 5. მთლიანად დიდი ასოებით
print("დიდი ასოებით:", updated_sentence.upper())

# 6. მთლიანად პატარა ასოებით
print("პატარა ასოებით:", updated_sentence.lower())





#2

name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
favorite_language = input("Enter your favorite programming language: ")
hobby = input("Enter your hobby: ")

print()
print("========== MY PROFILE ==========")
print()
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print()
print("================================")