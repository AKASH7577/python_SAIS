import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file Exits")
    except Exception as err:
        print(f'an exception occured as {err}')


    def update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
            

    def CreateAccount(self):
        info = {

            "name": input("Tell Your name : "),
            "age": input("Tell Your age : "),
            "email": input("Tell Your email: "),
            "pin": input("Tell You,r pin : "),
            "accountNo": 1234,
            "balance" : 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("Acccout has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("plse note down your account number ")

            Bank.data.append(info)
            Bank.update()
        
        

user = Bank()
print("Press 1 For the Create the account")
print("Press 2 For the Deposite the Money")
print("Press 3 For the  Withdraw the Money")
print("Press 4 For Details")
print("Press 5 For the Updating the details")
print("Press 6 For Delete the  account")


check = int(input("Tell Your Response : "))

if check == 1:
    user.CreateAccount()
# elseif check == 2
#     user.DepositeMoney()
# elseif check == 3
#     user.WithdrawMoney()
# elseif check == 4
#     user.CheckDetails()
# elseif check == 5:
#     user.UpdateDetails()
# elseif check == 6:
#     user.DeleteAccount()
# else:
#     print("Enter the valid Input(In number)")