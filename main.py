def activity_history():
    pass

def check_attendance():
    pass

def claculate_paycheck():
    pass

def main():
    while True:
        user_input = int(input("This is the Menu.\nPlease enter a number: "))
        match user_input:
            case 1:
                claculate_paycheck()
            case 2:
                check_attendance()
            case 3:
                activity_history()
            case _: 
                return

main()

