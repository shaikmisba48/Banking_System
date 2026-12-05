import open_exisiting_acc as ac
import close_acc as c_ac
import database as db




while True:
    print("1.Create Account\n"
        "2.Open Existing Account\n"
        "3.Close Account\n"
        "4.Exit\n")
    try:
     choice1=int(input("Select your choice :"))
    except ValueError:
        print("Please enter a number from  1 to 3.")
        continue
  




    
    


    if choice1==1:
        name=input("Enter your full name : ")
        account_type=input("Enter your account type(Savings or Current) : ")

        account_no=db.add_account(name,account_type)
        
        print("Your account created succefully and Your account number is ;",account_no)
    elif choice1==2:
        ac.open_existing_account()
        print("Open existing account")

    elif choice1==3:
        try:
            c_ac.close_acc()
        except ValueError as error:
            print(error3)

    elif choice1==4:
        print("Exit") 
        break
        
               



















