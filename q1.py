
class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity


    def increase_stock(self, amount):
        self.quantity += amount

    def decrease_stock(self, amount):
        self.quantity -= amount

    def inventory_value(self):
        return self.quantity * self.price

    def is_in_stock(self):
       if self.quantity > 0:
        print("In stock")
       else:
        print("not in stock")

    def __str__(self):
        return (f"{self.product_id} - {self.name} |"
              f"Qty:{self.quantity} | Price: ${self.price}"
        )


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        for p in self.products:
            if product.id == p.id:
                print("Cannot add duplicate IDs")
                return
        self.products.append(product)

    def remove_product(self, product_id):
        self.products = [p for p in self.products if p.product_id != product_id]

    def get_product(self, product_id):
        for p in self.products:
            if p.id == product_id:
                return p

    def total_inventory_value(self):
        total = 0
        for p in self.products:
            total += p.inventory_value()
        return total

    def get_products_sorted(self):
        print(self.products)

p = Product("P1", "Keyboard", 1200, 10)
inv = Inventory()
inv.add_product(p)
print(inv.total_inventory_value())










