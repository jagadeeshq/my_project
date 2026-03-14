#ATM machine work flow
print("welcome....")

#ATM card insertion
print("insert the card")
prop=1
bal=9000
c=int(input("you want to insert a card then enter number '1' :"))
if c == prop:
    print("\nLanguages Available:")
    print("1. English")
    print("2. Telugu")
    print("3. Hindi")
    input("Select language: ")
    pin = int(input("Enter your PIN:"))
    if pin == 1500:
        print("1.Balance enquiry")
        print("2.Withdraw amount")
        choice = input("Enter '1' for balance or '2' for withdraw: ")

        #balance enquiry
        if choice=="1":
            print(bal)
        #amount withdrawal
        elif choice=="2":
            wd=int(input("Enter the amount how much you want to withdraw:"))
            if wd>bal:
                print("Insufficient balance!")
            else:
                print("Processing wait.....")
                print("Remaining balance is:",bal-wd)
        else:
            print("pleas select correct one...")
        print("Thankyou.")
    else:
        print("Invalid PIN!...")
        print(" When you enter wrong PIN  more then 3 attempts.")
        print(" warning!...Your card is blocked 24-hours for security reasons")
else:
    print("Please insert your card properly!")






