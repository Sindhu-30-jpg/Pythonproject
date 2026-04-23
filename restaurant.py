class Restaurant:
    def __init__(self, name, menu):
        self.name = name
        self.menu = menu

    def show_menu(self):
        print(f"\nMenu for {self.name}:")
        for key, value in self.menu.items():
            print(f"{key}. {value[0]} : ₹{value[1]}")