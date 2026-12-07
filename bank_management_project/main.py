import random
import string
import json
from pathlib import Path

class Bank:
    data = [] # temporary user data of bank...
    database = Path(__file__).parent / 'data.json' # this is used to fetch the data.json file inside the current directory....

        #load the data from data.json after program is running.
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists.....")
    except Exception as err:
        print(f"an error is occured as {err}")


    # creating an account....
    def createAccount(self):
        user_info = {
            "name" : input("Enter your name = "),
            "age" : int(input("Enter your age = ")),
            "address" : input("Enter your address = "),
            "adhar_no" : input("Enter your 12 digit adhar no = "),
            "pin" : int(input("Enter 4 digit pin = ")),
            "balance" : int(input("Enter amount = ")) if input("are you want to add some initial balance (y/n) = ").lower() =="y" else 0,
            "account_no" : Bank.__generateAccountNo(),
            "user_name": Bank.__generateUserName()
        }

        if user_info["age"] < 18 or not user_info["adhar_no"].isdigit() or len(user_info["adhar_no"]) != 12 or len(str(user_info["pin"])) != 4:
            print("Please enter correct details.....")
            return
        else:
            Bank.data.append(user_info)
            Bank.__update()
            print("Acccount creared succesfully.....")
            for i in user_info:
                print(f"{i} = {user_info[i]}")

            print("Plese note your Account no and user name.....")


    # check the details of the account....
    def checkDetails(self):
        try:
            account_no = input("Enter your account no = ")
            pin = int(input("Enter your pin = "))
            
            for user_data in Bank.data:
                if user_data["account_no"] == account_no and user_data["pin"] == pin:
                    for i in user_data:
                        print(f"{i} = {user_data[i]}")
                    break
            else:
                print(f"No such bank account with no {account_no} .....")

        except Exception as err:
            print(f"an error is occured as {err}")


    # update the details of an acccount....
    def updateDetails(self):
        try:
            account_no = input("Enter your account no = ")
            pin = int(input("Enter your pin = "))

            for user_data in Bank.data:
                if user_data["account_no"] == account_no and user_data["pin"] == pin:
                    #name, address, pin
                    newName = input("Enter the name if you want otherwise press Enter = ")
                    newAddress = input("Enter the address if you want otherwise press Enter = ")
                    newPin = input("Enter the 4 digit pin if you want otherwise press Enter = ")

                    if newName != "":
                        user_data["name"]=newName
                    if newAddress != "":
                        user_data["address"]=newAddress
                    if newPin != "" and newPin.isdigit() and len(newPin) == 4:
                        user_data["pin"] = int(newPin)

                    print("Bank detail updated succesfully.....")
                    break
            else:
                print(f"No such bank account with no {account_no} .....")
            Bank.__update()
        except Exception as err:
            print(f"an error is occured as {err}")


    # withdraw the amount from account....
    def withdraw(self):
        try:
            account_no = input("Enter your account no = ")
            pin = int(input("Enter your pin = "))

            for user_data in Bank.data:
                if user_data["account_no"] == account_no and user_data["pin"] == pin:
                    withdrawAmount = int(input("Enter the amount that you want to withdraw = "))
                    if user_data["balance"] < withdrawAmount:
                        print("your account have not sufficient balance.....")
                    else:
                        user_data["balance"]-=withdrawAmount
                        print(f"₹{withdrawAmount} has been successfully withdrawn from your account ending in XXXXXX{user_data["account_no"][-4:]}. Available balance: ₹{user_data["balance"]}")
                    break
            else:
                print(f"No such bank account with no {account_no} .....")
            Bank.__update()
        except Exception as err:
            print(f"an error is occured as {err}")    


    # deposit the amount in your account....
    def deposit(self):
        try:
            account_no = input("Enter your account no = ")
            pin = int(input("Enter your pin = "))

            for user_data in Bank.data:
                if user_data["account_no"] == account_no and user_data["pin"] == pin:
                    depositAmount = int(input("Enter the amount that you want to deposit = "))
                    if depositAmount>10000 or depositAmount<=0:
                        print("you can deposit maximum amount 10000 or not 0")
                    else:
                        user_data["balance"]+=depositAmount
                        print(f"₹{depositAmount} has been successfully deposited into your account ending in XXXXXX{user_data["account_no"][-4:]}. Available balance: ₹{user_data["balance"]}. Thank you for banking with us.")
                    break
            else:
                print(f"No such bank account with no {account_no} .....")
            Bank.__update()
        except Exception as err:
            print(f"an error is occured as {err}")        


    # deleteing your account.....
    def deleteAccount(self):
        try:
            account_no = input("Enter your account no = ")
            pin = int(input("Enter your pin = "))

            for i,user_data in enumerate(Bank.data):
                if user_data["account_no"] == account_no and user_data["pin"] == pin:
                    confirmation = input("you really want to delete your account (y/n) = ")
                    if confirmation.lower() == "y":
                        Bank.data.pop(i)
                        Bank.__update()
                        print("Account deleted succesfully.....")
                    else:
                        print("Thank you for banking with us.")
                    break
            else:
                print(f"No such bank account with no {account_no} .....")
            
        except Exception as err:
            print(f"an error is occured as {err}")    



 # ** this is a private class method doenot accesed directly by using an object of that class ** 

    # function to update the data.json file with updated Bank.data....
    @classmethod
    def __update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(cls.data))

    # function to generate a random 10 digit account no at the time of creating a account.....
    @classmethod
    def __generateAccountNo(cls):
        #account no
        account_no = random.choices(string.digits,k=10)
        random.shuffle(account_no)

        return "".join(account_no)

    # function to generate a random username at the time of creating a account....
    @classmethod
    def __generateUserName(cls):
        #user name
        digit = random.choices(string.digits,k=4)
        char = random.choices(string.ascii_letters,k=4)
        spec_char = ['@']

        user_name = digit+char+spec_char
        random.shuffle(user_name)

        return "".join(user_name)



# this is the basic menu or functionality of bank management system.....
print("Press 1 for creating a bank account ")
print("Press 2 for check details of a bank account ")
print("Press 3 for updating details of a bank account ")
print("Press 4 for withdrawing money from bank account ")
print("Press 5 for depositing money in bank account ")
print("Press 6 for deleting a bank account ")


customer_input= input("Enter your option between this = ")

user = Bank()
if customer_input=="1":
    user.createAccount()
elif customer_input=="2":
    user.checkDetails()
elif customer_input=="3":
    user.updateDetails()
elif customer_input=="4":
    user.withdraw()
elif customer_input=="5":
    user.deposit()
elif customer_input=="6":
    user.deleteAccount()
else:
    print("Please choose right option....")
