import sqlite3
import csv
from datetime import date, timedelta
from mailer import *

#db functions

# prints the whole database
def read(cursor):
    cursor.execute("""
        SELECT * FROM leads
        """)
    result = cursor.fetchall()
    print(result)
    return result

# work in progress first have to implement days_due in everything
def out_of_date(cursor):
    # we import today's date and we convert it in the same format of our dates
    today_date = date.today()

    # we cycle through each row of the table
    print(f'The following rows are due:')

    due_leads = []
    for row in cursor.execute("SELECT * FROM leads"):

        
        # we get the last contact date and we convert it to datetime
        last_contact = date.fromisoformat(row[1])
        
        # then we make the due date summing it with the days_due field
        due_date = last_contact + timedelta(days=int(row[2]))
        
        #we compare the result with today's date
        if due_date < today_date:
            print(f'{row}  was due on the {due_date}')
            due_leads.append(row)
    return due_leads


def out_of_date_notification(cursor):
    due_leads = out_of_date(cursor)

    if len(due_leads) > 0:
        follow_up_remainder(due_leads)

    else:
        print('All leads are up to date')
        
# add row
def add_entry(element,date,days_due,cursor):  #as entry add input from user
    cursor.execute("""
        INSERT INTO leads (lead_name, last_contact, days_due)
        VALUES (?,?,?)""", (element,date, days_due))  

def edit_date(element,date,cursor): #edit previous element date
    cursor.execute("""
        UPDATE leads
        SET last_contact = (?)
        WHERE lead_name = (?)""", (date,element))

def edit_days(element,days_due,cursor): #edit previous element days
    cursor.execute("""
        UPDATE leads
        SET days_due = (?)
        WHERE lead_name = (?)""", (days_due,element))

def add_column(element, cursor):
    cursor.execute(f"""
            ALTER TABLE leads
            ADD COLUMN {element}""")
    
def remove_column(element,cursor):
    cursor.execute(f"""
        ALTER TABLE leads
        DROP COLUMN {element}""")

def remove_row(element,cursor):
    cursor.execute(f"""
        DELETE FROM leads
        WHERE lead_name = (?)""", (element,))

def print_table(order):
    return(f"""
    SELECT lead_name,last_contact FROM leads ORDER BY {order})
""")

def export_csv(db_name, cursor):
    file_path = db_name

    cursor.execute("""
    SELECT * FROM leads
    """)
    rows = cursor.fetchall()
    
    with open(file_path, "w", newline="") as f:
    # Python will open whatever path the user typed!
        writer = csv.writer(f)
        writer.writerows(rows)

def import_csv(db_name, cursor):
    file_path = db_name
    
    with open(file_path, "r", newline="") as f:
    # Python will open whatever path the user typed!
        reader = csv.reader(f)
        next(reader, None)

        for row in reader:
            cursor.execute("""
        INSERT INTO leads (lead_name, last_contact, days_due)
        VALUES (?, ?, ?)
    """, (row[0], row[1], int(row[2])))

    return
    

#function to manage the triage of the new entries to the db
def new_query(input_data,cursor):

    if (input_data[1] == 'add' and input_data[2] != 'col'):
        add_entry(input_data[2], input_data[3],input_data[4],cursor)

    # this will trigget the print usage text of main.py
    if (input_data[1] == 'add' and input_data[2] == 'col'):
        add_column(input_data[3],cursor)

    # edit entries date or days
    if (input_data[1] == 'edit' and input_data[2] == 'date'):
        edit_date(input_data[3],input_data[4],cursor)

    if (input_data[1] == 'edit' and input_data[2] == 'days'):
        edit_days(input_data[3],input_data[4],cursor)

    ## remove column/row
    if (input_data[1] == 'del' and input_data[2] == 'col'):
        remove_column(input_data[3],cursor)

    if (input_data[1] == 'del' and input_data[2] == 'row'):
        remove_row(input_data[3],cursor)

    if (input_data[1] == 'due'):
        return out_of_date(cursor)

    if (input_data[1] == 'mail'):
        return out_of_date_notification(cursor)

    if (input_data[1] == 'import'):
        return import_csv(input_data[2], cursor)
    
    if (input_data[1] == 'export'):
        return export_csv(input_data[2], cursor)

    