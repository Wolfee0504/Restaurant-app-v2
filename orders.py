from menu import MENU


def take_order()->dict:
    order = {}
    while True:
        item_name = input(
            "Mit szeretnél rendelni? "
            "(Enter a rendelés befejezéséhez): "
        ).strip()

        if item_name == "":
            break

        if item_name in MENU:            
            quantity_text = input("Hány adagot szeretnél? ").strip()

            if not quantity_text.isdigit():
                print("Kérlek, egész számot adj meg.")
                continue

            quantity = int(quantity_text)

            if quantity <= 0:
                print("A mennyiség legalább 1 legyen.")
                continue

            order[item_name] = order.get(item_name, 0) + quantity            
            print(f"Hozzáadva: {quantity} db {item_name} - {MENU[item_name] * quantity} Ft")
        else:
            print("Ez az étel nem szerepel az étlapon. Próbáld újra.")
    #print(order)
    return order

def calculate_total(order):
    total = sum(MENU[item_name]*quantity for item_name, quantity in order.items())
    return total


def input_positive_integer(prompt: str) -> int:
    while True:
        user_input = input(prompt).strip()

        try:
            value = int(user_input)
        except ValueError:
            print("Pozitív egész számot adj meg.")
            continue
        if value >= 0:
            return value
        print("A számnak pozitívnak kell lennie.")

