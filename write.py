import datetime

def save_inventory_to_file(product_data):
    """
    Save the current inventory state to the products file
    Update all product information including stock levels
    Parameter: product_data - A dictionary containing product information
    Returns nothing: Writes directly to productsfile.txt
    """
    
    file = open("productsfile.txt", "w")
    for product_id, product_details in product_data.items():
        file.write(",".join(product_details) + "\n")
    file.close()
    print("Inventory updated successfully!")

#Generating invoice after selling products
def invoice_generate(customer_name, products_sold, total_amount, delivery_option, shipping_charge):
    """
    Generates a sale invoice including customer information, purchased items with quantities and prices, shipping charges,
    total amount, saves invoice as unique text file, displays invoice in terminal

    Parameters: customer_name: str - Name of purchasing customer
    products_sold: dict - Dictionary of sold products with details
    total_amount: float - Total transaction amount
    delivery_option: str - 'ship' or 'pickup'
    shipping_charge: float - Calculated shipping cost

    Returns nothing: Generates invoice file and displays to console
    """   
    current_date = datetime.datetime.now()
    
    year = str(current_date.year)
    month = str(current_date.month)
    day = str(current_date.day)
    hour = str(current_date.hour)
    minute = str(current_date.minute)
    second = str(current_date.second)

    # Generate unique filename
    unique_num = year + month + day + hour + minute + second
    file_name = unique_num + ".txt"
    
    # Create file content
    file_content = []
    file_content.append("               ----------WeCare Wholesale Solutions----------\n")
    file_content.append("               ----------Maitidevi, Kathmandu----------------\n")
    file_content.append("               ----------Phone No: 9855334422----------------\n\n")
    
    file_content.append("Customer Name: " + customer_name + "\n")
    file_content.append("Date: " + year + "-" + month + "-" + day + "\n\n")
    file_content.append("Delivery Option: " + delivery_option + "\n\n")
    
    file_content.append("------------------------------------------------------------\n")
    file_content.append("Items Purchased:\n")
    file_content.append("------------------------------------------------------------\n")

    count = 1    
    for product, details in products_sold.items():
        file_content.append(str(count) + ". " + product + " (" + details['brand'] + ")\n")
        file_content.append("   Quantity Sold: " + str(details['quantity']) + "\n")
        file_content.append("   Free Items:    " + str(details['free_items']) + "\n")
        file_content.append("   Unit Price:    Rs." + str(details['price_per_item']) + "\n")
        file_content.append("   Total:         Rs." + str(details['total_amount']) + "\n\n")
        count += 1
        
    file_content.append("------------------------------------------------------------\n")
    if delivery_option == "ship":
        file_content.append("Shipping Charge:          Rs." + str(shipping_charge) + "\n")

    file_content.append("------------------------------------------------------------\n")
    file_content.append("Total Amount Payable: Rs." + str(total_amount) + "\n")
    file_content.append("------------------------------------------------------------\n")
    file_content.append("           Thank you for your purchase!\n")
    file_content.append("------------------------------------------------------------\n")

    # Write to file (keeping your original file handling)
    file = open(file_name, "w")
    for line in file_content:
        file.write(line)
    file.close()

    # Display in terminal with formatting
    print("\n" + "=" * 60)
    print("                              INVOICE")
    print("=" * 60)
    print("".join(file_content))  # Print the same content as in the file
    print("=" * 60)

#Generating restock invoice after purchasing the products
def restock_invoice_generate(vendor_name, products_restocked, total_amount):
    """
    Generates a detailed restock invoice which includes vendor information, date/time of transaction, Restocked items and quantities with price, Total amount, Saves invoice as unique file, and display invoice to terminal

    Parameters: vendor_name: str - Name of the vendor
    products_restocked: dict - Dictionary of restocked products with details
    total_amount: float - Total restocking cost
    
    Returns nothing: Generates invoice file and displays in terminal
    """
# Get current date and time for invoice timestamp
    current_date = datetime.datetime.now()
    
    # Create timestamp components
    year = str(current_date.year)
    month = str(current_date.month)
    day = str(current_date.day)
    hour = str(current_date.hour)
    minute = str(current_date.minute)
    second = str(current_date.second)

    # Generate unique filename
    unique_num = year + month + day + hour + minute + second
    file_name = "restock_" + unique_num + ".txt"
    
    # Create file content
    file_content = []

     # Header section
    file_content.append("               ----------WeCare Wholesale Solutions----------\n")
    file_content.append("               ----------Maitidevi, Kathmandu----------\n")
    file_content.append("               ----------Phone No: 9855334422----------\n\n")

    # Vendor and date information
    file_content.append("Vendor Name: " + vendor_name + "\n")
    file_content.append("Date: " + year + "-" + month + "-" + day + "\n\n")

    # Items section header
    file_content.append("------------------------------------------------------------\n")
    file_content.append("Items Restocked:\n")
    file_content.append("------------------------------------------------------------\n")

    # Add each restocked product to invoice
    count = 1    
    for product, details in products_restocked.items():
        file_content.append(str(count) + ". " + product + " (" + details['brand'] + ")\n")
        file_content.append("   Quantity Restocked: " + str(details['quantity']) + "\n")
        file_content.append("   Unit Cost:         Rs." + str(details['cost_per_item']) + "\n")
        file_content.append("   Total:             Rs." + str(details['total_amount']) + "\n\n")
        count += 1
        
    #Footer with total amount and closing message
    file_content.append("------------------------------------------------------------\n")
    file_content.append("Total Amount Payable: Rs." + str(total_amount) + "\n")
    file_content.append("------------------------------------------------------------\n")
    file_content.append("           Thank you for restocking with us!\n")
    file_content.append("------------------------------------------------------------\n")

    # Write invoice content to file
    file = open(file_name, "w")
    for line in file_content:
        file.write(line)
    file.close()


    # Display invoice in terminal with formatting
    print("\n" + "=" * 60)
    print("                              RESTOCK INVOICE")
    print("=" * 60)
    print("".join(file_content))  # Print the same content as in the file
    print("=" * 60)

    
    



