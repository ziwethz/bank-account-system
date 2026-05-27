from bank_account import BankAccount

def test_deposit():
    account = BankAccount("Ali", 100)
    account.deposit(50)
    assert account.balance == 150

def test_withdraw_success():
    account = BankAccount("Ayşe", 200)
    account.withdraw(50)
    assert account.balance == 150

def test_withdraw_insufficient_funds():
    account = BankAccount("Veli", 50)
    success = account.withdraw(100)
    
    assert success is False 
    assert account.balance == 50