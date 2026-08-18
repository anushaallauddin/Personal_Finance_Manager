from finance import FinanceManager, Transaction
from datetime import datetime


manager = FinanceManager()


while True:

    print("\n========== PERSONAL FINANCE MANAGER ==========")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Show Total Income")
    print("4. Show Total Expenses")
    print("5. Show Current Balance")
    print("6. Search by Category")
    print("7. Category-wise Expense Analysis")
    print("8. Financial Insights")
    print("9. Search by Type")
    print("10. Monthly Report")
    print("11. Yearly Report")
    print("12. Delete Transaction")
    print("13. Exit")

    choice = input("\nEnter your choice: ")


    # ==============================
    # ADD TRANSACTION
    # ==============================

    if choice == "1":

        try:

            transaction_id = (
                max(
                    [
                        transaction.transaction_id
                        for transaction in manager.transactions
                    ],
                    default=0
                ) + 1
            )

            # Date
            date = input(
                "Enter Date (YYYY-MM-DD): "
            ).strip()

            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                print(
                    "Invalid date! Please use YYYY-MM-DD format."
                )
                continue

            # Category
            category = input(
                "Enter Category: "
            ).strip()

            if not category:
                print("Category cannot be empty.")
                continue

            # Description
            description = input(
                "Enter Description: "
            ).strip()

            if not description:
                print("Description cannot be empty.")
                continue

            # Amount
            amount = float(
                input("Enter Amount: ")
            )

            if amount <= 0:
                print(
                    "Amount must be greater than zero."
                )
                continue

            # Transaction Type
            print("\nSelect Transaction Type:")
            print("1. Income")
            print("2. Expense")

            type_choice = input(
                "Enter choice: "
            )

            if type_choice == "1":

                transaction_type = "Income"

            elif type_choice == "2":

                transaction_type = "Expense"

            else:

                print(
                    "Invalid transaction type."
                )
                continue

            # Create Transaction
            transaction = Transaction(
                transaction_id,
                date,
                category,
                description,
                amount,
                transaction_type
            )

            manager.add_transaction(transaction)

        except ValueError:

            print(
                "Invalid input! Please enter a valid amount."
            )


    # ==============================
    # VIEW TRANSACTIONS
    # ==============================

    elif choice == "2":

        manager.view_transactions()


    # ==============================
    # TOTAL INCOME
    # ==============================

    elif choice == "3":

        total_income = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Income"
        )

        print(
            f"\nTotal Income: {total_income:,.2f}"
        )


    # ==============================
    # TOTAL EXPENSES
    # ==============================

    elif choice == "4":

        total_expenses = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Expense"
        )

        print(
            f"\nTotal Expenses: {total_expenses:,.2f}"
        )


    # ==============================
    # CURRENT BALANCE
    # ==============================

    elif choice == "5":

        total_income = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Income"
        )

        total_expenses = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Expense"
        )

        balance = total_income - total_expenses

        print(
            f"\nCurrent Balance: {balance:,.2f}"
        )


    # ==============================
    # SEARCH BY CATEGORY
    # ==============================

    elif choice == "6":

        category = input(
            "Enter Category: "
        ).strip().lower()

        found = False

        print(
            "\n========== CATEGORY RESULTS =========="
        )

        for transaction in manager.transactions:

            if transaction.category.lower() == category:

                print(
                    f"{transaction.transaction_id} | "
                    f"{transaction.date} | "
                    f"{transaction.category} | "
                    f"{transaction.amount:.2f} | "
                    f"{transaction.transaction_type}"
                )

                found = True

        if not found:

            print(
                "No transactions found for this category."
            )


    # ==============================
    # CATEGORY-WISE EXPENSE ANALYSIS
    # ==============================

    elif choice == "7":

        category_totals = {}

        for transaction in manager.transactions:

            if transaction.transaction_type == "Expense":

                category = transaction.category

                if category in category_totals:

                    category_totals[category] += (
                        transaction.amount
                    )

                else:

                    category_totals[category] = (
                        transaction.amount
                    )

        print(
            "\n========== EXPENSE BY CATEGORY =========="
        )

        if not category_totals:

            print("No expense transactions found.")

        else:

            for category, amount in sorted(
                category_totals.items(),
                key=lambda x: x[1],
                reverse=True
            ):

                print(
                    f"{category:<20} : {amount:,.2f}"
                )


    # ==============================
    # FINANCIAL INSIGHTS
    # ==============================

    elif choice == "8":

        total_income = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Income"
        )

        total_expenses = sum(
            transaction.amount
            for transaction in manager.transactions
            if transaction.transaction_type == "Expense"
        )

        balance = total_income - total_expenses

        category_totals = {}

        for transaction in manager.transactions:

            if transaction.transaction_type == "Expense":

                category = transaction.category

                category_totals[category] = (
                    category_totals.get(category, 0)
                    + transaction.amount
                )

        if category_totals:

            highest_category = max(
                category_totals,
                key=category_totals.get
            )

            highest_category_amount = (
                category_totals[highest_category]
            )

        else:

            highest_category = "N/A"
            highest_category_amount = 0

        if total_income > 0:

            savings_rate = (
                balance / total_income
            ) * 100

        else:

            savings_rate = 0

        print(
            "\n========== FINANCIAL INSIGHTS =========="
        )

        print(
            f"Total Income        : "
            f"{total_income:,.2f}"
        )

        print(
            f"Total Expenses      : "
            f"{total_expenses:,.2f}"
        )

        print(
            f"Current Balance     : "
            f"{balance:,.2f}"
        )

        print(
            f"Highest Spending Category : "
            f"{highest_category}"
        )

        print(
            f"Amount Spent on Category : "
            f"{highest_category_amount:,.2f}"
        )

        print(
            f"Savings Rate        : "
            f"{savings_rate:.2f}%"
        )

        if balance > 0:

            print(
                "\nStatus: You are currently saving money."
            )

        elif balance == 0:

            print(
                "\nStatus: Your income and expenses are equal."
            )

        else:

            print(
                "\nStatus: Your expenses are higher than your income."
            )


    # ==============================
    # SEARCH BY TYPE
    # ==============================

    elif choice == "9":

        print("\n1. Income")
        print("2. Expense")

        type_choice = input(
            "Enter choice: "
        )

        if type_choice == "1":

            transaction_type = "Income"

        elif type_choice == "2":

            transaction_type = "Expense"

        else:

            print("Invalid choice.")
            continue

        found = False

        print(
            f"\n========== {transaction_type.upper()} =========="
        )

        for transaction in manager.transactions:

            if transaction.transaction_type == transaction_type:

                print(
                    f"{transaction.transaction_id} | "
                    f"{transaction.date} | "
                    f"{transaction.category} | "
                    f"{transaction.amount:.2f}"
                )

                found = True

        if not found:

            print("No transactions found.")


    # ==============================
    # MONTHLY REPORT
    # ==============================

    elif choice == "10":

        month = input(
            "Enter Month (YYYY-MM): "
        ).strip()

        monthly_income = 0
        monthly_expenses = 0

        for transaction in manager.transactions:

            if transaction.date.startswith(month):

                if transaction.transaction_type == "Income":

                    monthly_income += transaction.amount

                elif transaction.transaction_type == "Expense":

                    monthly_expenses += transaction.amount

        monthly_balance = (
            monthly_income - monthly_expenses
        )

        print(
            "\n========== MONTHLY REPORT =========="
        )

        print(
            f"Month            : {month}"
        )

        print(
            f"Total Income     : "
            f"{monthly_income:,.2f}"
        )

        print(
            f"Total Expenses   : "
            f"{monthly_expenses:,.2f}"
        )

        print(
            f"Monthly Balance  : "
            f"{monthly_balance:,.2f}"
        )


    # ==============================
    # YEARLY REPORT
    # ==============================

    elif choice == "11":

        year = input(
            "Enter Year (YYYY): "
        ).strip()

        yearly_income = 0
        yearly_expenses = 0

        for transaction in manager.transactions:

            if transaction.date.startswith(year):

                if transaction.transaction_type == "Income":

                    yearly_income += transaction.amount

                elif transaction.transaction_type == "Expense":

                    yearly_expenses += transaction.amount

        yearly_balance = (
            yearly_income - yearly_expenses
        )

        print(
            "\n========== YEARLY REPORT =========="
        )

        print(
            f"Year             : {year}"
        )

        print(
            f"Total Income     : "
            f"{yearly_income:,.2f}"
        )

        print(
            f"Total Expenses   : "
            f"{yearly_expenses:,.2f}"
        )

        print(
            f"Yearly Balance   : "
            f"{yearly_balance:,.2f}"
        )


    # ==============================
    # DELETE TRANSACTION
    # ==============================

    elif choice == "12":

        try:

            transaction_id = int(
                input(
                    "Enter Transaction ID to delete: "
                )
            )

            found = False

            for transaction in manager.transactions:

                if transaction.transaction_id == transaction_id:

                    manager.transactions.remove(
                        transaction
                    )

                    manager.save_transactions()

                    print(
                        "\nTransaction deleted successfully!"
                    )

                    found = True
                    break

            if not found:

                print(
                    "Transaction ID not found."
                )

        except ValueError:

            print(
                "Please enter a valid transaction ID."
            )


    # ==============================
    # EXIT
    # ==============================

    elif choice == "13":

        print(
            "\nThank you for using "
            "Personal Finance Manager!"
        )

        break


    # ==============================
    # INVALID CHOICE
    # ==============================

    else:

        print(
            "\nInvalid choice! "
            "Please select 1-13."
        )