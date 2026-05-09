class Store:
    def __init__(self):
        self.products = {
            "phone": 1000,
            "laptop": 2000,
            "tablet": 500
        }

    def get_product_price(self, product_name):

        if product_name not in self.products:
            raise ValueError("Product not found")

        return self.products[product_name]

    def calculate_discount(self, amount, customer_type):

        if amount < 0:
            raise ValueError("Negative amount")

        if customer_type == "standard":
            return amount * 0.05

        elif customer_type == "premium":
            return amount * 0.10

        elif customer_type == "vip":
            return amount * 0.15

        else:
            raise ValueError("Unknown customer type")

    def calculate_total(self, cart):

        if len(cart) == 0:
            raise ValueError("Cart is empty")

        total = 0

        for item in cart:

            if item not in self.products:
                raise ValueError("Invalid product")

            total += self.products[item]

        return total