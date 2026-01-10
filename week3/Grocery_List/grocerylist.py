def main():
    shopping_list = {}
    try: 
        while True :
            item = input()
            if item in shopping_list :
                shopping_list[item] += 1
            else:
                shopping_list[item] = 1
    except EOFError:
        for item, count in shopping_list.items():
            print(f"{count} {item}")
    
main()