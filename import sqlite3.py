import sqlite3

# 1. Connect to the database (This creates 'expenses.db' if it doesn't exist)
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

def setup_database():
    # 2. Create the table using SQL
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            amount REAL,
            description TEXT
        )
    ''')
    conn.commit() # Save the changes

def add_expense():
    print("\n--- Add New Expense ---")
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category (e.g., Food, Transport, Utilities): ")
    amount = float(input("Enter Amount: "))
    description = input("Enter a short description: ")
    
    # 3. INSERT data into the table
    cursor.execute('''
        INSERT INTO expenses (date, category, amount, description)
        VALUES (?, ?, ?, ?)
    ''', (date, category, amount, description))
    
    conn.commit()
    print("Success: Expense added to the database.")

def view_expenses():
    print("\n--- All Expenses ---")
    # 4. SELECT all data
    cursor.execute('SELECT * FROM expenses')
    rows = cursor.fetchall()
    
    if not rows:
        print("No expenses found.")
        return
        
    print(f"{'ID':<5} | {'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 65)
    for row in rows:
        print(f"{row[0]:<5} | {row[1]:<12} | {row[2]:<15} | ${row[3]:<9.2f} | {row[4]}")

def view_summary():
    print("\n--- Expense Summary by Category ---")
    # 5. Use SQL math (SUM) and GROUP BY to calculate totals
    cursor.execute('''
        SELECT category, SUM(amount) FROM expenses
        GROUP BY category
    ''')
    rows = cursor.fetchall()
    
    if not rows:
        print("No data to summarize.")
        return
        
    print(f"{'Category':<15} | {'Total Spent'}")
    print("-" * 30)
    for row in rows:
        print(f"{row[0]:<15} | ${row[1]:.2f}")

def delete_expense():
    print("\n--- Delete Expense ---")
    expense_id = input("Enter the ID of the expense to delete: ")
    
    # 6. DELETE data based on ID
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    
    # cursor.rowcount tells us how many rows were affected by the last command
    if cursor.rowcount > 0:
        print(f"Success: Expense ID {expense_id} has been deleted.")
    else:
        print("Error: Expense ID not found.")

def main():
    setup_database()
    
    while True:
        print("\n" + "="*30)
        print(" EXPENSE TRACKER (SQL) ")
        print("="*30)
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Category Summary")
        print("4. Delete Expense")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_summary()
        elif choice == '4':
            delete_expense()
        elif choice == '5':
            print("Closing database connection... Goodbye!")
            conn.close() # Always close the database when done
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()