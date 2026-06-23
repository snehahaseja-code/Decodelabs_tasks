# ================================================================
#   EXPENSE TRACKER — DecodeLabs Industrial Training
#   Project 2 | Batch 2026
#   Author  : Sneha Haseja
#   Concept : Accumulator Pattern + Defensive Coding (IPO Model)
# ================================================================

total = 0.0         
count = 0            

print("=" * 52)
print("     Welcome to your DecodeLabs Expense Tracker  ")
print("     Build: 2026 | Programmed by: Sneha Haseja")
print("=" * 52)
print("        Enter an expense amount to add it.")
print("         Type  'quit'  when you are done.")
print("-" * 52)


while True:

  
    user_input = input("\n  Enter expense (or 'quit'): ").strip()

  
    if user_input.lower() == "quit":
        break

 
    try:
        expense = float(user_input)   

        if expense < 0:
            print("  Negative amounts not allowed. Try again.")
            continue                 


        total += expense
        count += 1

        print(f"  Rs. {expense:,.2f} added  │  Running total: Rs. {total:,.2f}")

    except ValueError:
      
        print("  Invalid input. Please enter a number (e.g. 500 or 49.99).")


print("\n" + "=" * 52)
print("                 EXPENSE REPORT")
print("=" * 52)
print(f"          Total transactions : {count}")
print(f"                 Total spent : Rs. {total:,.2f}")
print("=" * 52)
print("             Session closed. Goodbye!")
print("=" * 52)