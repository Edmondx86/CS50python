import re

month = [
    None,
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    output_the_date()

def output_the_date():
    try:
        date_number = input("Date: ")
        pattern1 = r"^(\d{1,2})/(\d{1,2})/(\d{4})$"
        pattern2 = r"^(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2}), (\d{4})$"
        match1 = re.match(pattern1, date_number)
        match2 = re.match(pattern2, date_number)
        if match1:
            month_num, day, year = match1.groups()
            print(f"{year}-{int(month_num):02}-{int(day):02}")
        elif match2:
            month_name, day, year = match2.groups()
            month_num = month.index(month_name)
            print(f"{year}-{month_num:02}-{int(day):02}")   
        else:
            raise ValueError
    except (ValueError, IndexError):
        print("Invalid date format. Please use MM/DD/YYYY or 'Month Day, Year'.")
        return

main()