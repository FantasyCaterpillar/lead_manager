import sqlite3
import sys
from db_interactions import *

def help():
        print("""
                usage:

                python3 main.py <add> <lead_name> <last_contact> <days_due>
                python3 main.py <add> <col> <column_name>
        
                python3 main.py <edit> <days/date> <lead_name> <new_date/new_days_due> - to edit last_contact/days_due
                        
                python3 main.py <del> <col/row> <name> - to remove a column/row
                
                Make sure last_contact is YYYY-MM-DD with zero padding for single digit numbers
                
                python3 main.py <help> to see usage again
                """)
        sys.exit(1)

def main():
    #We connect to our database(creating it if it doesn't exist)
    #inside there is the path to the file so we can eventually set it for something independent
    dbfile = "database/lead_management.db"

    #con is the connection to the database ( it will be created first time if not opens the previous one)
    con = sqlite3.connect(dbfile)

    #we make a cursor to allow us to execute and fetch results from SQL queries
    cur = con.cursor()

    #we check that our table is present if not we create it
    cur.execute("""
    CREATE TABLE IF NOT EXISTS LEADS (
        lead_name TEXT,
        last_contact TEXT,
        days_due INTEGER)
""")
    
    print(f'sys argv is {sys.argv}')
    
    if sys.argv[1] == 'help':
        help()
        con.close()

    if sys.argv[1] != 'read':
        new_query(sys.argv, cur)
        con.commit()

    else:
        read(cur)
        return

    con.close()

if __name__ == "__main__":
    main()