
import json
from pathlib import Path
import string
import random

class Bank:
    database = 'data.json'
    data = []

    # Load existing database
    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                data = json.load(fs)
        else:
            print("No such file exists. Creating new database.")
    except Exception as err:
        print(f"An exception occurred: {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data, indent=4))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        schar = random.choices("@#$!%^", k=1)
        account_id = alpha + num + schar
        random.shuffle(account_id)
        return "".join(account_id)

    def createaccount(self):
        info = {
            "name": input("Tell your name: "),
            "age": int(input("Tell your age: ")),
            "email": input("Tell your email: "),
            "pin": input("Tell your PIN: "),
            "account": Bank.__accountgenerate(),
            "balance": 0
        }

        if info['age'] < 18 or len(info['pin']) != 4 or not info['pin'].isdigit():
            print("Sorry, you cannot create your account.")
        else:
            print("Account has been created successfully!")

            for key, value in info.items():
                if key != "pin":
                    print(f"{key}: {value}")

            print("Please note down your account number.")

            Bank.data.append(info)
            Bank.__update()


user = Bank()

print("1. Create an account")
print("2. Deposit money")
print("3. Withdraw money")
print("4. Bank details")
print("5. Update details")
print("6. Delete account")

check = int(input("Tell your response: "))

if check == 1:
    user.createaccount()



print("Thank you for using our services!")