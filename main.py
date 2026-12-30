
from menu import MENU
from orders import take_order, calculate_total
from database import save_order, list_orders, initialize_database, get_order, delete_order, add_items_to_order



def display_menu():
    print("Étlap:")
    for étel, ár in MENU.items():
        print(f"{étel}: {ár} Ft")

""" Nem tudom kell-e ez még... test miatt megtartom"""
def display_order_summary(order, total):
    if total == 0:
        print("Nem rendeltél semmit.")
    else:
        print("\nRendelés:")
        for item_name, quantity in order.items():
            item_total = MENU[item_name] * quantity
            print(f"- {quantity} db {item_name}: {item_total} Ft")  
        print(f"Végösszeg: {total} Ft")





def main():
    initialize_database()
    while True:
        print("\n1. Új rendelés")
        print("2. Rendelések listázása")
        print("3. Rendelés törlése")
        print("4. Rendelés részleteinek megtekintése")
        print("0. Kilépés")

        choice = input("Válassz: ").strip()

        if choice == "1":
            display_menu()
            order = take_order()
            order_id = save_order(order)
            print(f"Mentett rendelés azonosítója: {order_id}")
            total = calculate_total(order)
            print(f"Végösszeg: {total} Ft")

        elif choice == "2":
            list_orders()


        elif choice == "3":
            list_orders()
            order_id_text = input(
                "Melyik rendelést szeretnéd törölni? (0 = vissza): "
            ).strip()

            if order_id_text == "0":
                continue

            if not order_id_text.isdigit():
                print("Az azonosító egész szám legyen.")
                continue

            deleted = delete_order(int(order_id_text))

            if deleted:
                print("A rendelés sikeresen törölve.")
            else:
                print("Nincs ilyen azonosítójú rendelés.")
                    
        

        elif choice == "4":
            list_orders()
            order_id_text = input(
                            "Melyik rendelést szeretnéd megnézni? (0 = vissza): "
                        ).strip()
            if order_id_text == "0":
                continue

            if not order_id_text.isdigit():
                print("Az azonosító egész szám legyen.")
                continue

            order_details = get_order(int(order_id_text))

            if order_details is None:
                print("Nincs ilyen azonosítójú rendelés.")
                continue

            print(
                f"\nRendelés #{order_details['id']} — "
                f"{order_details['created_at']}"
                )
            for item in order_details["items"]:
                item_total = item["quantity"] * item["unit_price"]
                print(
                    f"- {item['quantity']} db {item['item_name']}: "
                    f"{item_total} Ft"
                )
            print(f"Végösszeg: {order_details['total']} Ft")

        elif choice == "5":
            list_orders()
            try:
                order_id_text = int(input("Add meg a rendelés azonosítóját: "))
            except ValueError:
                print("Az azonosító csak egész szám lehet.")
                continue

            if order_id_text == "0":
                continue

            display_menu()
            new_items = take_order()

            if not new_items:
                print("Nem adtál meg új tételeket.")
            elif add_items_to_order(order_id_text, new_items):
                print("A rendelés frissítése sikerült.")
            else:
                print("A rendelés nem található, vagy a megadott tételek érvénytelenek.")


        elif choice == "0":
                    break
        
        else:
            print("Érvénytelen választás.")
        

if __name__ == "__main__":
    main()




