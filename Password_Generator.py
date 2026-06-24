import random as rn
def password_Generator():
    len=int(input("Enter_your_password_length:- "))
    chara="ABCDEFGHIJKLMNOPQRSTUVWYZabcdefghijklmnopqrstuvwxyz1234567890!@#$%^&*()"
    password=""
    for i in range(len):
        password+=rn.choice(chara)
    print(password)
password_Generator()