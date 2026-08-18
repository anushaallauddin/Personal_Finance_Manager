import csv


class Transaction:
    def __init__(self, transaction_id, date, category, description, amount, transaction_type):
        self.transaction_id = transaction_id
        self.date = date
        self.category = category
        self.description = description
        self.amount = float(amount)
        self.transaction_type = transaction_type

    def to_dict(self):
        return {
            "ID": self.transaction_id,
            "Date": self.date,
            "Category": self.category,
            "Description": self.description,
            "Amount": self.amount,
            "Type": self.transaction_type
        }


class FinanceManager:

    def __init__(self):
        self.transactions = []
        self.load_transactions()

    def load_transactions(self):
        try:
            with open("transactions.csv", "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    transaction = Transaction(
                        int(row["ID"]),
                        row["Date"],
                        row["Category"],
                        row["Description"],
                        float(row["Amount"]),
                        row["Type"]
                    )

                    self.transactions.append(transaction)

        except FileNotFoundError:
            self.transactions = []

    def save_transactions(self):
        with open("transactions.csv", "w", newline="", encoding="utf-8") as file:

            fieldnames = [
                "ID",
                "Date",
                "Category",
                "Description",
                "Amount",
                "Type"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for transaction in self.transactions:
                writer.writerow(transaction.to_dict())

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_transactions()

        print("\nTransaction added successfully!")

    def view_transactions(self):

        if not self.transactions:
            print("\nNo transactions available.")
            return

        print("\n========== ALL TRANSACTIONS ==========")

        for transaction in self.transactions:

            print(f"ID          : {transaction.transaction_id}")
            print(f"Date        : {transaction.date}")
            print(f"Category    : {transaction.category}")
            print(f"Description : {transaction.description}")
            print(f"Amount      : {transaction.amount:.2f}")
            print(f"Type        : {transaction.transaction_type}")
            print("-" * 40)