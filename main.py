from read import read_products
from operations import display_products, sell_products, restock_products

# Read inventory data from file
product_data=read_products()

#Welcome message
print("\n\n")
print("                             ======== WeCare Wholesale Solutions ========")
print("\n")
print("                            Maitidevi, Kathmandu  |  Phone: 9855443322")
print("                                    Email: contact@wecare.com ")
print("\n")

print("-----------------------------------------------------------------------------------------------------------------------------------")
print("                              >>> Welcome to WeCare Management Portal <<<")
print("                              We're truly glad to have you with us today!")
print("-----------------------------------------------------------------------------------------------------------------------------------")
print("\n")

# Main Menu
while True:
    # Displaying options for user interaction
    print("\n--- Main menu ---")
    print("1. Display Products")
    print("2. Sell Products")
    print("3. Restock Products")
    print("4. Exit from the system")

    # Taking user input 
    choice = input("Enter your choice: ")
    
    #Option 1: Display all available products
    if choice == "1":
        display_products()
        
    # Option 2: Sell products to a customer     
    elif choice == "2":
        product_data=sell_products()

    # Option 3: Restock inventory from vendor
    elif choice == "3":
        product_data=restock_products()

    # Option 4: Exit the program
    elif choice == "4":
        print("Thank you for using our system, Have a good day!!")
        break
    
    #Invalid choice
    else:
        print("Invalid choice. Please select again")
