menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

menu_map = {name.lower():(name, price) for name, price in menu.items()}

def main():
    order()
    
def order():
    total = 0
    while True:
        try: 
            item = input("Item:").strip()
            key = item.lower()
            if key in menu_map:
                total += menu_map[key][1]
                print(f"Total: ${total}")
            else:
                print("The dish isn't on the menu!Please change another")
        except EOFError:
            print(f"\nFinal Total:${total}") 
            return
            
main()