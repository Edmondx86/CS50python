def main():
    fraction = get_fraction()
    if fraction >= 99:
        print("F")
    elif fraction <= 1:
        print("E")
    else:
        print (f"{fraction}%")

def get_fraction():
    while True:
        try:
            fraction =  input("Fraction: ")
            numerator,denomerator = fraction.split('/')
            num = int(numerator)
            den = int(denomerator)
            return int(num/den*100)
        except (ValueError, ZeroDivisionError):
            print("Please input the valid value")
        
main()
