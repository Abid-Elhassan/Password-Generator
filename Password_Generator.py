import random
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
length=int(input("Enter password's desired lenght: "))
password=""
for i in range (length):
    password += random.choice(characters)
print("Your generated password is:",password)

