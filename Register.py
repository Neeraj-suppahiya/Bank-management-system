#USER REGISTRATION SIGN IN & SIGN UP:
from database import *
from customer import *
from bank import Bank
import random

def SignUp():
    username=input("Create Username : ")
    temp=db_query(f"SELECT username FROM customers where username ='{username}';")
    if temp:
        print("Username is not available")
        SignUp()
    elif not temp:
        print('Username Valid please proceed')
        password=input('Create Password: ')
        name=input('Enter Your Name : ')
        age=int(input('Enter Your age: '))
        city=input('Enter Your city: ')
        while True:
            account_number=int(random.randint(10000000,99999999))
            temp=db_query(f"SELECT account_number FROM customers where account_number='{account_number}'")
            if temp:
                continue
            else:
                print(f"Your account_number is {account_number}")
                break
    
    cobj=Customer(username,password,name,age,city,account_number)
    cobj.createuser()
    bobj=Bank(username,account_number)
    bobj.create_transaction_table()


def SignIn():
    username=input('Enter username : ')
    temp=db_query(f"SELECT username FROM customers where username ='{username}';")
    if temp:
        while True:
            password = input(f"Welcome {username.capitalize()} Enter Password: ")
            temp = db_query(f"SELECT password FROM customers where username = '{username}';")
            # print(temp[0][0])
            if temp[0][0] == password:
                print("Sign IN Succesfully")
                return username
            else:
                print("Wrong Password Try Again")
                continue
    else:
        print("Enter Correct Username")
        SignIn()