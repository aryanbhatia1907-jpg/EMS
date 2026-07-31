from itertools import count

#  ----Error-Handling----

class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class InvalidNameError(Exception):
    pass


class SameAccountTransferError(Exception):
    pass


#   ----Main-Class----

class Acc:
    __acc_generator = count(1000000001)
    total_acc = 0


#   ----Constructor----

    def __init__(self, name, amount):
        print("--Lena na Dena Bank-- ")

        if not isinstance(name, str):
            raise InvalidNameError("Name must be string")

        name = name.strip()

        if len(name) < 3:
            raise InvalidNameError("Name must contain at least 3 letters")

        if not name.replace(" ", "").isalpha():
            raise InvalidNameError("Name should contain alphabets only!")

        self._valid_amount(amount, allow_zero=True)

        self.name = name.title()
        self.acc_no = next(Acc.__acc_generator)
        self._balance = float(amount)

        Acc.total_acc += 1
        print("Account Created Successfully!!")

    @staticmethod
    def _valid_amount(amount, allow_zero=False):
        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Amount must be a number")

        if allow_zero:
            if amount < 0:
                raise InvalidAmountError("Opening balance can't be negative")
        elif amount <= 0:
            raise InvalidAmountError("Amount must be greater than 0")

    def _valid_transaction(self, amount):
        if amount > self._balance:
            raise InsufficientBalanceError("Insufficient balance!")


#   ----Deposit----

    def deposit(self, amount):
        try:
            self._valid_amount(amount)
            self._balance += amount
            print(f"Rs. {amount} deposited successfully!")
        except InvalidAmountError as err:
            print(err)


#   ----Withdraw----

    def withdraw(self, amount):
        try:
            self._valid_amount(amount)
            self._valid_transaction(amount)
            self._balance -= amount
            print(f"Rs. {amount} withdrawn successfully!")
        except (InvalidAmountError, InsufficientBalanceError) as err:
            print(err)

#   ----Transfer----

    def transfer(self, receiver, amount):
        try:
            if self == receiver:
                raise SameAccountTransferError("Cannot transfer money to the same account!")

            if not isinstance(receiver, Acc):
                raise TypeError("Receiver must be an Acc object")

            self._valid_amount(amount)
            self._valid_transaction(amount)

            self._balance -= amount
            receiver._balance += amount
            print("Transfer successful!")
        except (InvalidAmountError, InsufficientBalanceError, SameAccountTransferError, TypeError) as err:
            print(err)
  
  
#   ----Loan----
            
    def loan(self, loa):
        self.loa = loa
        if self.balance > 10000:
            print("You are eligible to take Loan!")
            self._balance += loa
            print(f"Loan of Rs.{loa} added to your account")
        else:
            print("Oh! Sorry, Your Balance is insufficient to take loan.")
 
 
#   ----Loan-Interest----
            
    def repay(self,time):
        tot = (self.loa * 5 * time) / 100
        total_amount_bank = self.loa + tot
        months = time * 12
        monthly_emi = total_amount_bank / months

        print(f"\n\nTotal Interest : ₹{tot:.2f}")
        print(f"Total Repaying Amount : ₹{total_amount_bank:.2f}")
        print(f"Monthly EMI : ₹{monthly_emi:.2f}")


#   ----Balance----

    @property
    def balance(self):
        return self._balance


#   ----Display-Info----

    def display(self):
        print("-" * 30)
        print(f"Account Holder : {self.name}")
        print(f"Account Number : {self.acc_no}")
        print(f"Balance        : Rs.{self._balance:.2f}")
        print("-" * 30)

    def __str__(self):
        return f"{self.name} ({self.acc_no})"

    def __eq__(self, other):
        if not isinstance(other, Acc):
            return False
        return self.acc_no == other.acc_no


s1 = Acc("Rahul", 10000)
s2 = Acc("Rohan", 5000)
s1.display()
s1.transfer(s2, 500)
s1.deposit(1000)
s1.withdraw(100)
print(s1.balance)
s1.display()
s2.display()
s1.loan(1000)
print("Balance :",s1.balance)
s1.repay(3)
print("Balance :",s1.balance)
