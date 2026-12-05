#closing account
import sqlite3
import database as db



def close_acc():
        account_no=input("Enter Your Account number :")
        row=db.get_account(account_no)

        if row[2]==0 :
                connect=sqlite3.connect("Bank_Accounts.db")
                cursor=connect.cursor()
                try:
                        cursor.execute("""DELETE FROM Transaction_history WHERE Account_Number=?""",(account_no,))
                        cursor.execute("""DELETE FROM Bank_Accounts WHERE Account_Number = ?""",(account_no,))
                                
                                
                        connect.commit()
                        print(f"Account and Transaction History deleted of account number: {account_no}")
                except sqlite3.Error:
                        connect.rollback()
                        raise
                finally:
                        connect.close()
        else:
                raise(ValueError("Balance Should be Empty before closing the account"))
                














        