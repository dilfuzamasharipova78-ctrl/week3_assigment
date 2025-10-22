print("=== Arcade Game Center Calculator ===")
print("Enter game type: classic, modern, or premium")
print("Type 'done' when finished playing")

total = 0
while True:
    size = input("\nEnter game type: ")
    if size == "done":
        break
    if size == "classic":
        price = 0.50
    elif size == "modern":
        price = 1.50
    elif size == "premium":
        price = 2.50
    else:
        print("\nInvalid size! Please enter small, medium or large.")
        continue
    total += price 
    print(f"Price: ${price}")
    print(f"Current total: ${total}")

print("\n=== Game Summary ===")    
print(f"Subtotal: ${total}")
if total > 19:
    print(f"Token_bonus_credit: -$1.50")
else: 
    print("Token_bonus_credit: $0") 
if total > 19:
    print(f"Final Total: ${total - 3}")
else:
    print(f"Final Totaal: ${total}")
print("Thank you for playing!") 
            