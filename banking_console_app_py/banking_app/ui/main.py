import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from model.account import Account

def main():

    account1 = Account(
        account_number= 1,
        holder_name="Sekar",
        balance=5000
    )

    account1.display_account_info()
    print("=== DEPOSIT OPERATION ==")
    account1.deposit(2000)
    print("=== WITHDRAW OPERATION ==")
    account1.withdraw(8000)
    print("=== WITHDRAW OPERATION ==")
    account1.withdraw(1000)
    account1.display_account_info()

if __name__ == "__main__":
    main()