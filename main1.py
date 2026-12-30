from menu import MENU
from orders import take_order, calculate_total
from database import save_order, list_orders, initialize_database, get_order, delete_order



def display_menu():
    print("Étlap:")
    for étel, ár in MENU.items():
        print(f"{étel}: {ár} Ft")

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
            orders = list_orders()

            if not orders:
                print("Még nincs elmentett rendelés.")
                continue

            for saved_order in orders:
                print(
                    f"#{saved_order['id']} | "
                    f"{saved_order['created_at']} | "
                    f"{saved_order['total']} Ft"
                )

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

        elif choice == "3":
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
            
        elif choice == "0":
            break

        else:
            print("Érvénytelen választás.")
    
   
if __name__ == "__main__":
    main()

