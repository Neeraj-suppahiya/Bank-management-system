#Bank Services::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
from database import *
import datetime
class Bank:
    
    def __init__(self,username,account_number):
        self.__username=username
        self.__account_number=account_number
        self.create_transaction_table

    def create_transaction_table(self):
        db_query(f"CREATE TABLE IF NOT EXISTS {self.__username}_details"
        f"(timedate VARCHAR(30),"
        f"account_number INTEGER,"
        f"remarks VARCHAR(30),"
        f"amount INTEGER)")

    def deposit(self,amount):
        temp=db_query(f"SELECT balance,account_number FROM customers WHERE username='{self.__username}';")
        var=amount+temp[0][0]
        db_query(f"UPDATE customers SET balance='{var}' WHERE username='{self.__username}';")
        self.balanceenquiry()
        db_query(f"INSERT INTO {self.__username}_details VALUES("f"'{datetime.datetime.now()}',"
        f"'{self.__account_number}',"
        f"'Amount deposited',"
        f"{amount}"")")
        print('Amount successfully deposit')

    def withdraw(self,amount):
        temp=db_query(f"SELECT balance,account_number FROM customers WHERE username='{self.__username}';")
        if amount>temp[0][0]:
            print('Insufficient Balance')
        else:
            var=temp[0][0]-amount
            db_query(f"UPDATE customers SET balance='{var}' WHERE username='{self.__username}';")
            self.balanceenquiry()
            db_query(f"INSERT INTO {self.__username}_details VALUES("f"'{datetime.datetime.now()}',"
            f"'{self.__account_number}',"
            f"'Amount Withdrawn',"
            f"{amount}"")")
            print('Amount successfully Withdrawn')

    def balanceenquiry(self):
        temp=db_query(f"SELECT balance FROM customers WHERE username='{self.__username}';")
        print(f"{self.__username} balance is {temp[0][0]}")

    def FundTransfer(self,reciever,amount):
        temp=db_query(f"SELECT balance,account_number FROM customers WHERE username='{self.__username}';")
        if amount>temp[0][0]:
            print('Insufficient Balance')
        else:
            temp2=db_query(f"SELECT balance FROM customers WHERE account_number='{reciever}';")
            var=temp[0][0]-amount
            var2=amount+temp2[0][0]
            db_query(f"UPDATE customers SET balance='{var}' WHERE username='{self.__username}';")
            db_query(f"UPDATE customers SET balance='{var2}' WHERE account_number='{reciever}';")
            reciever_username=db_query(f"SELECT username FROM customers WHERE account_number='{reciever}';")
            self.balanceenquiry()
            db_query(f"INSERT INTO {reciever_username[0][0]}_details VALUES("f"'{datetime.datetime.now()}',"
            f"'{reciever}',"
            f"'Amount Recieved from-->{self.__account_number}',"
            f"{amount}"")")

            db_query(f"INSERT INTO {self.__username}_details VALUES("f"'{datetime.datetime.now()}',"
            f"'{self.__account_number}',"
            f"'Amount Transfered',"
            f"{amount}"")")
            print('Transfer successfull')