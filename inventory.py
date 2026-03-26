
inventory: list[dict[str, int, int]] = []
exit = False
while not exit:
    try:

        print("-"*40)
        print("MENU")
        print("-"*40)
        print(
        "1. ADD PRODUCT\n"
        "2. SHOW INVENTORY\n" 
        "3 CALCULATE STATISTICS\n" 
        "4. EXIT\n"
        )
    
        anser = int(input("choose the option: "))
        
        
        match anser: 
            case 1: 
                name_product: str = input("please enter the new product: ").strip()
                product_price: int = int(input("please enter the product price : ").strip())
                quantity: int = int(input("please enter how many do you want: ").strip())
                
                inventory.append({"Product name": name_product, 
                                "product price": product_price, 
                                    "quantity": quantity 
                                    })
                

            case 2:
                if len(inventory) < 1:
                    print("the inventory is empty")
                else:
                    for i, product in enumerate(inventory,1):
                        print(
                            f"{i}. product: {product["Product name"]} | price: {product["product price"]} | quantity: {product["quantity"]}"
                        )

            case 3:
                if len(inventory) < 1:
                    print("the inventory is empty")
                else:
                    for i, product in inventory:
                            total_value += product["product price"] * product["quantity"]
                            total_products += product["quantity"]
                            print(f"Total inventory value: {total_value}")
                            print(f"Total number of products: {total_products}")

            case 4:
                exit = True
                print("Thanks for using Laora Inventory. See you soon!")

            case _:
                print("please enter option valid")
                
                

    except ValueError: 
        print("please enter valid value")
    
   
       



    
