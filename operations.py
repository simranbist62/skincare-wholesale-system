from write import invoice_generate, restock_invoice_generate, save_inventory_to_file
from read import read_products
#To display products
def display_products():

    product_data=read_products() # Load inventory data

    """
    Displays all available products in a table format including product Id, name, brand, quantity, price and origin
    Calculates selling price (200% markup)

    No parameters required
    Returns nothing: Outputs product table in terminal
    """
    print("_" * 80)
    print("ID\tName\t\tBrand\t\tQty\tPrice\t\tOrigin")
    print("_" * 80)

    for key, value in product_data.items():
        # Calculate selling price (200% markup)
        cost_price = int(value[3])
        selling_price = cost_price * 2

        print(str(key) + "\t", end="")
        # Name 
        print(value[0] + ("\t" if len(value[0]) >= 8 else "\t\t"), end="")
        # Brand 
        print(value[1] + ("\t" if len(value[1]) >= 8 else "\t\t"), end="")
        
        #Qty
        qty = value[2]
        if len(qty) == 1:
            qty = " " + qty + " "  
        elif len(qty) == 2:
            qty = qty + " "        
        print(qty + "\t", end="")

        # Price
        print("Rs. " + str(selling_price) + "\t", end="")
        
        #  Origin
        if selling_price < 1000:
            print("\t" + value[4])
        else:
            print(value[4])

    print("_" * 80)

# function for selling products
def sell_products():
    product_data=read_products() # Load inventory data
    """
    Facilitates the customer purchase process like selecting products, updating stock and generating invoices
    No parameters required
    Returns nothing: handles user interaction, update stock, generate invoices
    """
    #Taking user input to enter their name
    while True:
        customer_name = input("Enter customer's name: ")
        try:
            int(customer_name)
            print("Customer name cannot be a number. Please enter a valid name.")
        except:
            if customer_name == "":
                print("Customer name cannot be empty. Please enter a valid name.")
            else:
                break
        
    print("\nSelect products to sell by entering their ID:")

    # Display available products
    display_products()

    products_sold = {}
    total_amount = 0
    shipping_charge = 0  # Initialize shipping_charge here with default value 0

    loop = True

    while loop == True:
        try:
            product_id = int(input("\nEnter Product ID: "))
        except:
            print("Invalid Product ID. Please enter a number.")
            continue

        if product_id == 0:
            print("Product ID cannot be 0. Please enter a valid Product ID.")
            continue

        if product_id not in product_data:
            print("Invalid Product ID. Please try again!")
            continue
        
        product_name = product_data[product_id][0]
        brand_name = product_data[product_id][1]
        cost_price = float(product_data[product_id][3])
        selling_price = cost_price * 2  # calculating selling price
        stock_available = int(product_data[product_id][2])

        print("\nProduct: " + product_name + ", Price: " + str(selling_price) + ", Available Stock: " + str(stock_available))

        while True:
            try:
                quantity = int(input("Enter quantity to sell: "))
            except:
                print("Invalid quantity. Please enter a valid number.")
                continue

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            # Check if enough stock is available or not
            if quantity > stock_available:
                print("Sorry! Not enough stock available.")
                continue

            # Applying buy 3 get 1 policy
            free_items = quantity//3
            total_items = quantity + free_items  # Free items included

            if total_items > stock_available:
                #Calculate maximum possible sale while maintaining the 3:1 ratio
                free_possible = stock_available // 4
                paid_possible = free_possible * 3
                remaining_items = stock_available - (paid_possible + free_possible)
    
            #Use all stock by adding remaining items to paid
                if remaining_items > 0:
                    paid_possible += remaining_items
    
                print("Sorry! Cannot fulfill your order. Maximum you can get is " + 
                str(paid_possible) + " items with " + str(free_possible) + 
                " free items.")
                continue
        
            break

        total_cost = selling_price * quantity  # Excluding price of free items
     
        # Update stock
        product_data[product_id][2] = str(stock_available - total_items)

        # Record sale
        products_sold[product_name] = {
            'brand': brand_name,
            'quantity': quantity,
            'free_items': free_items,
            'price_per_item': selling_price,
            'total_amount': total_cost
        }

        # update total amount
        total_amount += total_cost

        print("\nProduct: " + product_name + " sold! Quantity: " + str(quantity) + ", Free items: " + str(free_items) + ", Total Amount: " + str(total_cost))

        # Ask if the user wants to continue
        while True:
            try:
                continue_sale = input("Do you wish to continue? (yes/no): ").lower()

                if continue_sale == "yes":
                    break #continue loop
                elif continue_sale=="no":
                    loop = False
                    break
                else:
                    print("Invalid response! Please enter either yes or no.")

            except:
                print("Something went wrong. Please try again")
            
    # Ask for shipping or pickup

    while True:
        try:
            delivery_option = input("\nDo you want to ship your order or pickup from store? (ship/pickup): ").lower()
            if delivery_option == "ship":
                shipping_charge = 100  # Fixed shipping charge
                total_amount += shipping_charge
                break
            elif delivery_option == "pickup":
                shipping_charge = 0
                break
            else:
                print("Invalid option. Please enter either 'ship' or 'pickup'.")
        except:
            print("Something went wrong. Please try again.")

    #Generate sale invoice
    invoice_generate(customer_name, products_sold, total_amount, delivery_option, shipping_charge)

    # Save updated stock back to file
    save_inventory_to_file(product_data)

def restock_products():
    product_data=read_products() # Load inventory data
    """
    Handles the product restocking process like vendor information, product selection, product quantity, price updates, inventory updates, and invoice generation
    No parameters required
    Returns nothing: Processes restocking and generates invoice
    """
    #Get vendor information
    while True:
        vendor_name = input("Enter the name of the vendor: ")
        try:
            int(vendor_name)
            print("Vendor name cannot be a number. Please enter a valid name.")
        except:     
            if vendor_name == "":
                print("Vendor name cannot be empty. Please enter a valid name.")
            else:
                break
    
    print("\nSelect products to restock by entering their ID:")

    # Display available products
    display_products()
    
    #Dictionary to track restocked products and their details
    restocked_products = {}
    total_amount = 0

    while True:
        try:
            product_id = int(input("\nEnter Product ID to restock : "))
            
            if product_id == 0:
                print("Product ID cannot be 0. Please enter a valid Product ID.")
                continue
            
            # Validate product ID exists in inventory
            if product_id not in product_data:
                print("Invalid Product ID. Please try again!")
                continue
            
            # Extract product details from inventory
            product_name = product_data[product_id][0]
            brand_name = product_data[product_id][1]
            cost_price = float(product_data[product_id][3])
            stock_available = int(product_data[product_id][2])
            
            # Display product information to user
            print("\nProduct: " + product_name + ", Cost Price: Rs." + str(cost_price) + ", Available Stock: " + str(stock_available))

            while True:
                try:
                    quantity_input = int(input("Enter quantity to restock: "))

                    #check if quantity is a valid number
                    if quantity_input=="":
                        print("Quantity cannot be empty. Please enter a valid quantity.")
                        continue
                    
                    quantity=int(quantity_input)

                    if quantity <=0:
                        print("Quantity must be greater than zero. Please enter a valid quantity")
                        continue
                    break
                except ValueError:
                    print("Invalid quantity! Please enter a valid number.")
                    continue
           
            # Ask if user wants to update the price
            update_selling_price = input("Do you want to update the price? (yes/no): ").lower()
            if update_selling_price == "yes":
                while True:
                    try:
                        new_selling_price_input = int(input("Enter new price for " + product_name + ": "))
                        #check if price is a valid number
                        new_selling_price=int(new_selling_price_input)

                        if new_selling_price <=0:
                            print("Price must be greater than zero. Please enter a valid price")
                            continue
                        
                        product_data[product_id][3] = str(new_selling_price)  # Update cost price in product data
                        selling_price = new_selling_price  # Update cost price variable to the new price
                        print("Price updated to Rs." + str(new_selling_price))
                        break
                    except ValueError:
                        print("Invalid price. Keeping previous price Rs." + str(selling_price))
                    
            # Update stock
            product_data[product_id][2] = str(stock_available + quantity)
            total_cost = cost_price * quantity  # Calculate total restock cost

            # Record restock details for invoice
            restocked_products[product_name] = {
                'brand': brand_name,
                'quantity': quantity,
                'cost_per_item': cost_price,
                'total_amount': total_cost
            }

            # Update total restock amount
            total_amount += total_cost

            print("\nProduct: " + product_name + " restocked! Quantity: " + str(quantity) + ", Total Amount: Rs." + str(cost_price))
            
            # Ask if user wants to continue
            continue_restock = input("\nDo you wish to continue restocking? (yes/no): ").lower()
            if continue_restock != 'yes':
                break
            
        except:
            print("Invalid input. Please enter a valid number.")
            continue

    # Generate restock invoice
    restock_invoice_generate(vendor_name, restocked_products, total_amount)

    # Save updated stock back to file
    save_inventory_to_file(product_data)
