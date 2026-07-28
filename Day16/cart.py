class ShoppingCart():
    def __init__(self,shopper_name):
        self.shoppper_name = shopper_name
        self._item_list = []
        self.discount = 1
        self.has_discount = False
    def __str__(self):
        message = f"Shopper: {self.shoppper_name} items: {len(self._item_list)} Total: ${self.get_total()*self.discount}"
        return message
    def add_item(self,product,price):
        self._item_list.append((product,price))
    def remove_item(self,product):
        if any(product in item for item in self._item_list):
            found = [item for item in self._item_list if product in item]
            self._item_list.remove(found[0])
            print(f"Removed {product}.")
        else:
            print(f"{product} is not on the list")
            #print(self._item_list)
    def get_total(self):
        total = 0
        for item in self._item_list:
            total += item[1]
        return total
    def print_receipt(self):
        print("Thank you for shopping with us!\n")
        pre_total = self.get_total()
        post_total = self.get_total()*self.discount
        for product in self._item_list:
            print(f"item {product[0]} ....... ${product[1]}")

        if self.has_discount:
            print(f"You saved: {pre_total-post_total:.2f}")

        print(f"\nTotal = ${post_total}")  

    def apply_discount(self,discount_percent):
        self.discount = (100-discount_percent)/100

        if discount_percent == 0:
            self.has_discount = False
        else:
            self.has_discount = True
        



            

mariusz = ShoppingCart("Mariusz")
mariusz.add_item("apple",2.99)
mariusz.add_item("beer",12.99)
#mariusz.remove_item("apple")
mariusz.add_item("celery",5.99)

print(mariusz)
mariusz.print_receipt()

cart = ShoppingCart("Maya")  
cart.add_item("Coffee", 4.50)  
cart.add_item("Croissant", 3.25)  
cart.add_item("Notebook", 8.00)
cart.remove_item("Pen")
cart.apply_discount(10)

print(cart)
cart.print_receipt()


#print(mariusz._item_list)
#print(f"your bill comes to ${mariusz.get_total()}.")

