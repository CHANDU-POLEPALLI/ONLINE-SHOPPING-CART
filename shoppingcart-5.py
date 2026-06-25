from abc import ABC, abstractmethod

# ==================== BASE CLASS - PRODUCT ====================

class Product(ABC):
    _total_products = 0

    def __init__(self, product_id, name, price, quantity, category):
        self.__product_id = product_id
        self.__name = name
        self.__price = price
        self.__quantity = quantity
        self.__category = category

        Product._total_products += 1

    # Encapsulation using Properties

    @property
    def product_id(self):
        return self.__product_id

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @property
    def quantity(self):
        return self.__quantity

    @property
    def category(self):
        return self.__category

    # Abstract Method

    @abstractmethod
    def calculate_discount(self, amount):
        pass

    # Display Product

    def display_product(self):
        print(
            f"{self.product_id} | "
            f"{self.name} | "
            f"{self.price} | "
            f"{self.category}" )

    # Class Method

    @classmethod
    def get_total_products(cls):
        return cls._total_products

    # Static Method

    @staticmethod
    def calculate_gst(amount):
        return amount * 0.18


# ==================== ELECTRONICS ====================

class Electronics(Product):

    def __init__(self, product_id, name,price, quantity,brand, warranty_years):
        super().__init__(product_id,name,price,quantity,"Electronics")

        self.__brand = brand
        self.__warranty_years = warranty_years

    @property
    def brand(self):
        return self.__brand

    @property
    def warranty_years(self):
        return self.__warranty_years

    # Method Overriding (Polymorphism)

    def calculate_discount(self, amount):

        if amount > 50000:
            discount_rate = 15
        else:
            discount_rate = 5

        discount_amount = amount * discount_rate / 100

        return discount_rate, discount_amount


# ==================== CLOTHING ====================

class Clothing(Product):

    def __init__(self,product_id,name,price,quantity,size,fabric_type):
        super().__init__(product_id,name,price,quantity,"Clothing")
      
        self.__size = size
        self.__fabric_type = fabric_type

    @property
    def size(self):
        return self.__size

    @property
    def fabric_type(self):
        return self.__fabric_type

    # Method Overriding (Polymorphism)

    def calculate_discount(self, amount):

        if amount > 3000:
            discount_rate = 20
        else:
            discount_rate = 10

        discount_amount = amount * discount_rate / 100

        return discount_rate, discount_amount


# ==================== SHOPPING CART ====================

class ShoppingCart:

    def __init__(self):
        self.__cart_items = []

    # Add Product

    def add_item(self, product, quantity):

        for item in self.__cart_items:

            if item["product"].product_id == product.product_id:
                item["quantity"] += quantity
                return

        self.__cart_items.append(
            {
                "product": product,
                "quantity": quantity
            }
        )

    # Add Quantity

    def add_quantity(self, product_id, quantity):

        for item in self.__cart_items:

            if item["product"].product_id == product_id:
                item["quantity"] += quantity
                return True

        return False

    # Remove Quantity

    def remove_quantity(self, product_id, quantity):

        for item in self.__cart_items:

            if item["product"].product_id == product_id:

                if quantity >= item["quantity"]:
                    self.__cart_items.remove(item)

                else:
                    item["quantity"] -= quantity

                return True

        return False

    # Get Cart

    def get_cart(self):
        return self.__cart_items

    # Clear Cart

    def clear_cart(self):
        self.__cart_items.clear()

    # Check Empty Cart

    def is_empty(self):
        return len(self.__cart_items) == 0
# ==================== ELECTRONICS PRODUCTS ====================

electronics_products = {
    "1": Electronics("121", "Laptop(Dell)", 50000, 1, "Dell", 2),
    "2": Electronics("212", "Mobile(Vivo)", 15000, 1, "Vivo", 1),
    "3": Electronics("332", "Charger(Samsung)", 6000, 1, "Samsung", 1)
}


# ==================== MEN'S CLOTHING ====================

clothing_mens = {
    "1": Clothing("123", "Shirt(L)", 5000, 1, "L", "Cotton"),
    "2": Clothing("232", "Pant(L)", 6000, 1, "L", "Denim")
}


# ==================== WOMEN'S CLOTHING ====================

clothing_womens = {
    "1": Clothing("124", "Dress", 4000, 1, "M", "Silk"),
    "2": Clothing("234", "Top", 2500, 1, "S", "Cotton")
}


# ==================== KIDS CLOTHING ====================

clothing_kids = {
    "1": Clothing("125", "Kids_Tshirt", 1500, 1, "XS", "Cotton"),
    "2": Clothing("235", "Kids_Pant", 1200, 1, "S", "Denim")
}


# ==================== CREATE CART ====================

cart = ShoppingCart()


# ==================== MAIN PROGRAM ====================

print("\n" + "=" * 70)
print("          WELCOME TO ONLINE SHOPPING")
print("=" * 70)

while True:

    print("\n1.Electronics")
    print("2.Clothing")
    print("3.View Cart")
    print("4.Exit")

    choice = input("\nEnter your choice: ")

    # ==================== ELECTRONICS ====================

    if choice == "1":

        while True:

            print("\nElectronics")
            print("1.Laptop(Dell)-50000")
            print("2.Mobile(Vivo)-15000")
            print("3.Charger(Samsung)-6000")
            print("4.Go Back")

            product_choice = input("\nEnter product number (4 to go back): ")

            if product_choice == "4":
                break

            if product_choice in electronics_products:

                product = electronics_products[product_choice]

                quantity = int(input("Enter quantity: "))

                cart.add_item(product, quantity)

                print(f"{quantity} product(s) added to cart")

            else:
                print("Invalid Choice")


    # ==================== CLOTHING ====================

    elif choice == "2":

        while True:

            print("\nClothing")
            print("1.Mens")
            print("2.Womens")
            print("3.Kids")
            print("4.Go Back")

            clothing_choice = input("\nEnter your choice: ")

            if clothing_choice == "4":
                break


            # ==================== MENS ====================

            if clothing_choice == "1":

                while True:

                    print("\nMen's Section")
                    print("1.Shirt(L)-5000")
                    print("2.Pant(L)-6000")
                    print("3.Go Back")

                    product_choice = input("\nEnter product number: ")
                    

                    if product_choice == "3":
                        break

                    if product_choice in clothing_mens:

                        product = clothing_mens[product_choice]

                        quantity = int(input("Enter quantity: "))

                        cart.add_item( product, quantity )

                        print( f"{quantity} product(s) added to cart")

                    else:
                        print("Invalid Choice")


            # ==================== WOMENS ====================

            elif clothing_choice == "2":

                while True:

                    print("\nWomen's Section")
                    print("1.Dress-4000")
                    print("2.Top-2500")
                    print("3.Go Back")

                    product_choice = input("\nEnter product number: ")

                    if product_choice == "3":
                        break

                    if product_choice in clothing_womens:

                        product = clothing_womens[product_choice]

                        quantity = int(input("Enter quantity: "))

                        cart.add_item( product,quantity )

                        print(f"{quantity} product(s) added to cart")

                    else:
                        print("Invalid Choice")


            # ==================== KIDS ====================

            elif clothing_choice == "3":

                while True:

                    print("\nKids Section")
                    print("1.Kids_Tshirt-1500")
                    print("2.Kids_Pant-1200")
                    print("3.Go Back")

                    product_choice = input("\nEnter product number: ")

                    if product_choice == "3":
                        break

                    if product_choice in clothing_kids:

                        product = clothing_kids[product_choice ]

                        quantity = int(input("Enter quantity: "))
                        
                        cart.add_item(product,quantity )

                        print(f"{quantity} product(s) added to cart")

                    else:
                        print("Invalid Choice")

            else:
                print("Invalid Choice")
                    # ==================== VIEW CART ====================

    elif choice == "3":

        if cart.is_empty():

            print("\nCart is Empty!")

        else:

            print("\n" + "-" * 90)

            print("ID\tName\t\tPrice\tQty\tTotal\tDiscount\tFinal")
         
            print("-" * 90)

            total_amount = 0

            for item in cart.get_cart():

                product = item["product"]
                quantity = item["quantity"]

                total_price = product.price * quantity

                discount_rate, discount_amount = ( product.calculate_discount(total_price))
               
                final_price = (total_price - discount_amount )

                total_amount += final_price

                print(
                    f"{product.product_id}\t"
                    f"{product.name}\t"
                    f"{product.price}\t"
                    f"{quantity}\t"
                    f"{total_price}\t"
                    f"{discount_rate}%\t\t"
                    f"{final_price}")
                

            print("-" * 90)

            gst = Product.calculate_gst(total_amount)

            grand_total = total_amount + gst

            print(f"\nSub Total : {total_amount}")
            print(f"GST (18%) : {gst:.2f}")
            print(f"Grand Total : {grand_total:.2f}")

            # ==================== CART MENU ====================

            while True:

                print("\n1.Pay")
                print("2.Add Quantity")
                print("3.Remove Quantity")
                print("4.Go Back")

                pay_choice = input("\nEnter your choice: ")
             

                # ==================== PAYMENT ====================

                if pay_choice == "1":

                    print(f"\nTotal Amount To Pay : "
                        f"{grand_total:.2f}")
                    
                    print("\n1.UPI")
                    print("2.Credit Card")
                    print("3.Cash")

                    payment_choice = input("\nEnter payment choice: ")
                
                    if payment_choice == "1":
                        while True:
                          upi_id = input("Enter UPI ID: ")

                          if "@" not in upi_id:
                         
                           print("Enter-valid upi_id" )

                           continue
                         
                          pin = input("Enter PIN: ")
                
                          print("\nPayment Successful")
                    
                          print("Thank You For Shopping")
                      
                            
                      
                          cart.clear_cart()

                          exit()

                    elif payment_choice == "2":

                        card_no = input("Enter Card Number: ")
                     
                        cvv = input("Enter CVV: ")
                     
                        print( "\nPayment Successful")
                      
                        print("Thank You For Shopping")
                      
                        cart.clear_cart()

                        break

                    elif payment_choice == "3":

                        print("\nCash Payment Selected")
                     
                        print("Thank You For Shopping")
                      
                        cart.clear_cart()

                        break

                    else:

                         print("Invalid Payment Option")
                   
             
                # ==================== ADD QUANTITY ====================

                elif pay_choice == "2":

                    product_id = input("Enter Product ID: ")
                 
                    qty = int(input("Enter quantity to add: "))
                     

                    if cart.add_quantity(product_id,qty):
                    
                        print("Quantity Updated Successfully")
                   
                    else:

                        print("Product Not Found")
                

                # ==================== REMOVE QUANTITY ====================

                elif pay_choice == "3":

                    product_id = input("Enter Product ID: ")
                  
                    qty = int(input("Enter quantity to remove: "))
                 
                    if cart.remove_quantity(product_id,qty):

                        print(
                            "Quantity Updated Successfully")

                    else:

                        print("Product Not Found")

                elif pay_choice == "4":

                    break

                else:

                    print("Invalid Choice")

    # ==================== EXIT ====================

    elif choice == "4":

        print("\n" + "=" * 70)

        print("Thank You For Shopping With Us!")
    
        print("Visit Again")

        print("=" * 70)

        break

    else:

        print("Invalid Choice")