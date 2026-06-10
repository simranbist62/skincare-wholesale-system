def read_products():
    """
    Reads products from file and stores data into dictionary
    No parameters required
    """
    
    product_data = {}
    product_id = 1

    file = open("productsfile.txt", "r")
    data = file.readlines()

    for line in data:
        line = line.replace("\n", "")  # Remove newline character
        line = line.split(",")  # Split line into parts
        product_data[product_id] = line
        product_id = product_id + 1

    file.close()
    return product_data
