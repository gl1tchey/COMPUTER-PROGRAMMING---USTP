class ShoppingCart:
    def __init__(self):
        self.items = []

    def view_cart(self):
        if not self.items:
            print("Your cart is empty.")
            return

        print("\nItems in Cart:")
        for i, item in enumerate(self.items, start=1):
            print(f"{i}. {item}")

    def add_item(self):
        item = input("Enter item name: ").strip()

        if not item:
            print("Item name cannot be empty.")
            return

        self.items.append(item)
        print("Item added to cart.")

    def get_item_index(self):
        if not self.items:
            print("Cart is empty.")
            return None

        self.view_cart()

        while True:
            try:
                index = int(input("Select item number: ")) - 1
                if 0 <= index < len(self.items):
                    return index
                print("Invalid item number.")
            except ValueError:
                print("Please enter a valid number.")

    def remove_item(self):
        index = self.get_item_index()
        if index is None:
            return

        removed = self.items.pop(index)
        print(f"{removed} removed from cart.")

    def checkout(self):
        if not self.items:
            print("Your cart is empty.")
            return

        print("\nChecking out the following items:")
        for item in self.items:
            print("-", item)

        print("Checkout complete.")
        self.items.clear()


MENU = {
    "1": ("View Cart", "view_cart"),
    "2": ("Add Item", "add_item"),
    "3": ("Remove Item", "remove_item"),
    "4": ("Checkout", "checkout"),
}


def get_choice():
    print("\nShopping Cart Simulator")

    for key, (name, _) in MENU.items():
        print(f"{key}. {name}")
    print("5. Exit")

    while True:
        choice = input("Enter choice: ")
        if choice in MENU or choice == "5":
            return choice
        print("Invalid selection.")


def main():
    cart = ShoppingCart()

    while True:
        choice = get_choice()

        if choice == "5":
            break

        method_name = MENU[choice][1]
        method = getattr(cart, method_name)
        method()


if __name__ == "__main__":
    main()