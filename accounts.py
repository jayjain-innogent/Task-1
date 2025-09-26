from abc import ABC, abstractmethod


# Loan Interface
# OOPs: Abstraction, SOLID: ISP, SRP
# - Abstraction: defines "what" a loan should do, not "how"
# - SRP: class only deals with loan rules
# - ISP: separates loan responsibilities from accounts

class Loan(ABC):
    #method for calculating interest
    @abstractmethod
    def calculate_interest(self, principal, rate, time):
        """Calculate simple interest for the loan"""
        pass
    
    #method for returning loan type
    @abstractmethod
    def loan_type(self):
        """Return type of loan"""
        pass
    
    #method for checking eligibility based on credit score
    @abstractmethod
    def is_eligible(self, credit_score):
        """Check if user is eligible based on credit score"""
        pass



# HomeLoan implements Loan
# OOPs: Inheritance, Polymorphism
# SOLID: OCP (can add more loan types without modifying Loan)

class HomeLoan(Loan):

    #method for calculating interest
    def calculate_interest(self, principal, rate, time):
        return (principal * rate * time) / 100

    #method for returning loan type
    def loan_type(self):
        return "Home Loan"
    
    #method for checking eligibility based on credit score
    def is_eligible(self, credit_score):
        return credit_score >= 700



# PersonalLoan implements Loan

class PersonalLoan(Loan):

    #method for calculating interest
    def calculate_interest(self, principal, rate, time):
        return (principal * rate * time) / 100

    #method for returning loan type
    def loan_type(self):
        return "Personal Loan"
    
    #method for checking eligibility based on credit score
    def is_eligible(self, credit_score):
        return credit_score >= 650



# VehicleLoan implements Loan

class VehicleLoan(Loan):

    #method for calculating interest
    def calculate_interest(self, principal, rate, time):
        return (principal * rate * time) / 100

    #method for returning loan type
    def loan_type(self):
        return "Vehicle Loan"
    
    #method for checking eligibility based on credit score
    def is_eligible(self, credit_score):
        return credit_score >= 600



# Abstract Account
# OOPs: Abstraction, Encapsulation
# SOLID: SRP (manages only account operations), ISP (separated from Loan)

class Account(ABC):
    #constructor with account number, balance, and name
    def __init__(self, account_number, balance=0, name="Unknown"):
        self._account_number = account_number   # unique identifier
        self._balance = balance                 # protected account balance
        self.name = name                       # account holder name

    #method to return account type
    @abstractmethod
    def account_type(self):
        pass
    
    #method to withdraw money
    @abstractmethod
    def withdraw(self, amount):
        pass

    #method to deposit money
    @abstractmethod
    def deposit(self, amount):
        pass

    #method to get current balance
    @abstractmethod
    def get_balance(self):
        pass



# SavingAccount implements Account
# OOPs: Inheritance, Polymorphism
# SOLID: OCP (extended from Account), LSP (can substitute Account)

class SavingAccount(Account):

    #method to return account type
    def account_type(self):
        return "Saving Account"
    
    #method to withdraw money
    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            return True
        raise ValueError("Insufficient balance")
    
    #method to deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        return True
    
    #method to get current balance
    def get_balance(self):
        return self._balance
    
    #method to return interest rate
    def interest_rate(self):
        """Return saving account interest rate"""
        return 0.025  # 4% interest
    
    #method to calculate interest earned
    def calculate_interest(self):
        """Calculate interest earned on balance"""
        return self._balance * self.interest_rate()



# CurrentAccount implements Account
# OOPs: Inheritance, Polymorphism
# SOLID: OCP (extended from Account), LSP (can substitute Account)

class CurrentAccount(Account):

    # Returns account type
    def account_type(self):
        return "Current Account"
    
    # Allows withdrawal within balance + overdraft limit
    def withdraw(self, amount):
        # Allows withdrawal within balance + overdraft limit
        if amount <= (self._balance + self.overdraft_limit()):
            self._balance -= amount
            return True
        raise ValueError("Insufficient balance (even with overdraft)")
    
    # Deposits money into account
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        return True
    
    # Returns current balance
    def get_balance(self):
        return self._balance
    
    # Dynamic overdraft limit based on balance  
    def overdraft_limit(self):
        return 2.5 * self._balance


saving_acc_1 = SavingAccount("SA1001", 1000, "Alice")
current_acc_1 = CurrentAccount("CA1001", 2000, "Bob")

saving_acc_1.deposit(500)

print(f"{saving_acc_1.name} - {saving_acc_1.account_type()} Balance: RS.{saving_acc_1.get_balance()}")

print(saving_acc_1.calculate_interest())                                                                                                                                                                                                                                                                                                                                                                                         

