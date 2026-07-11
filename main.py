from Register import *
from bank import *
status=False
print("Welcome TO Neeraj's Banking Project")

while True:
    try:
        register= int(input("1.Sign up \n"
                            "2.Sign in "))
        if register==1 or register==2:
            if register==1:
                SignUp()
            elif register==2:
                user=SignIn()
                status=True
                break
        else:
            print('Please Enter Valid Input From The Options')
    
    except ValueError:
        print("Try again with numbers")

account_number=db_query(f"SELECT account_number FROM customers WHERE username='{user}'")

while status:
    print(f"Welcome {user} choose your banking service :\n")
    try:
        facilities= int(input("1.Balance enquiry \n"
                            "2.Cash deposit \n"
                            "3.Cash Withdraw \n"
                            "4.Fund Transfer \n"))
        if facilities>=1 or facilities<=4:
            if facilities==1:
                bobj=Bank(user,account_number[0][0])
                bobj.balanceenquiry()


            elif facilities==2:
                while True:
                    try:
                        amount=int(input('Enter amount to deposit : '))
                        bobj=Bank(user,account_number[0][0])
                        bobj.deposit(amount)
                        mydb.commit()
                        status=False
                    except ValueError:
                        print('Enter valid input')
                        continue
                
            elif facilities==3:
                while True:
                    try:
                        amount=int(input('Enter Amount to withdraw : '))
                        bobj=Bank(user,account_number[0][0])
                        bobj.Withdraw(amount)
                        mydb.commit()
                        status=False
                    except ValueError:
                        print('Enter valid input')
                        continue
                        
            elif facilities==4:
                while True:
                    try:
                        reciever=int(input("Enter reciever's account number : "))
                        amount=int(input('Enter amount to be transfered: '))
                        bobj=Bank(user,account_number[0][0])
                        bobj.FundTransfer(reciever,amount)
                        mydb.commit()
                        status=False
                    except ValueError:
                        print('Enter valid input')
                        continue
            
        else:
            print('Please Enter Valid Input From The Options')
            continue
    
    except ValueError:
        print("Try again with numbers")        
        continue