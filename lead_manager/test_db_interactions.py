import unittest
import os
from db_interactions import *
from main import *

class Test_db_interactions(unittest.TestCase):

    # run automatically every time at the start of the test
    def setUp(self):
        # initialize our test db
        self.con = sqlite3.connect(':memory:')
        self.cur = self.con.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS LEADS (
            lead_name TEXT,
            last_contact TEXT,
            days_due INTEGER
        )
""")
    # run automatically every time at the end of the test
    def tearDown(self):
        #closes the connection of our test db
        self.con.close()
        if os.path.exists("temp.csv"):
            os.remove("temp.csv")  # The file is gone!

    def test_add_and_read(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 test reading
        result = read(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],10)

    def test_edit_date(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 editing the date of the entry
        edit_date('John','26-07-01', self.cur)

        #2 test reading
        result = read(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-07-01')
        self.assertEqual(result[0][2],10)

    def test_edit_days(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 editing the days of the entry
        edit_days('John',15, self.cur)

        #2 test reading
        result = read(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],15)

    def test_add_column(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 adding a column to the table
        add_column('new_col', self.cur)

        #3 we grab the column names and quantity
        self.cur.execute("PRAGMA table_info(leads)")
        columns_info = self.cur.fetchall()

        column_names = []

        for col in columns_info:
            column_names.append(col[1])

        #4 assert the result matches

        # Column count:
        self.assertEqual(len(column_names), 4)

        # Check if a specific column exists:
        self.assertIn("new_col", column_names)   

    def test_remove_column(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 remove the column off the table
        remove_column('lead_name', self.cur)

        #3 we grab the column names and quantity
        self.cur.execute("PRAGMA table_info(leads)")
        columns_info = self.cur.fetchall()

        column_names = []

        for col in columns_info:
            column_names.append(col[1])

        #4 assert the result matches

        # Column count:
        self.assertEqual(len(column_names), 2)

        # Check if a column doesn't exist:
        self.assertNotIn("lead_name", column_names)   

    def test_remove_row(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 remove the row off the table
        remove_row('John', self.cur)

        #2 test reading
        result = read(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),0)

    def test_out_of_date(self):

        #1 adding directly a few entries
        add_entry('John','2026-01-01',10, self.cur)
        add_entry('Pierre','2026-01-03',300, self.cur)
        add_entry('Luigi','2026-12-05',10, self.cur)

        #2 test reading
        result = out_of_date(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),2)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'2026-01-01')
        self.assertEqual(result[0][2],10)
        self.assertEqual(result[1][0],'Pierre')
        self.assertEqual(result[1][1],'2026-01-03')
        self.assertEqual(result[1][2],300)

    def test_import_csv(self):
        # 1. An empty fake file in RAM:
        with open("temp.csv", "w", newline="") as f:
            f.write("lead_name,last_contact,days_due\n")
            f.write("John,26-01-01,10\n")

        # 2. we import it 
        import_csv('temp.csv', self.cur)
        
        # 3. we check if it was imported correctly(probably will get appended to our current file not replace it)
        result = read(self.cur)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],10)

    def test_export_csv(self):

        #1 we add a test entry
        add_entry('John','26-01-01',10, self.cur)

        #2 we call our export function
        export_csv('temp.csv', self.cur)

        #3 we check our exported file and we make check it
        with open("temp.csv", "r", newline="") as f:
            result = list(csv.reader(f))
            print(f'result is : {result}')

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(int(result[0][2]),10)


    def test_new_query_add(self):
        # 1. Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'add', 'John', '26-01-01', 10]

        # 2. Call your triage function directly
        new_query(fake_args, self.cur)

        #2 test reading
        result = read(self.cur)

        #3 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],10)

    def test_new_query_edit_date(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'edit', 'date', 'John', '26-07-01']

        #3 Call your triage function directly
        new_query(fake_args, self.cur)

        #4 test reading
        result = read(self.cur)

        #5 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-07-01')
        self.assertEqual(result[0][2],10)

    def test_new_query_edit_days(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'edit', 'days', 'John', 15]

        #3 Call your triage function directly
        new_query(fake_args, self.cur)

        #4 test reading
        result = read(self.cur)

        #5 assert the result matches
        self.assertEqual(len(result),1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],15)

    def test_new_query_add_column(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'add', 'col', 'new_col']

        #3 Call your triage function directly
        new_query(fake_args, self.cur)

        #4 we grab the column names and quantity
        self.cur.execute("PRAGMA table_info(leads)")
        columns_info = self.cur.fetchall()

        column_names = []

        for col in columns_info:
            column_names.append(col[1])

        #5 assert the result matches

        # Column count:
        self.assertEqual(len(column_names), 4)

        # Check if a specific column exists:
        self.assertIn("new_col", column_names)

    def test_new_query_del_column(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'del', 'col', 'lead_name']

        #3 Call your triage function directly
        new_query(fake_args, self.cur)

        #4 we grab the column names and quantity
        self.cur.execute("PRAGMA table_info(leads)")
        columns_info = self.cur.fetchall()

        column_names = []

        for col in columns_info:
            column_names.append(col[1])

        #5 assert the result matches

        # Column count:
        self.assertEqual(len(column_names), 2)

        # Check if a column doesn't exist:
        self.assertNotIn("lead_name", column_names)

    def test_new_query_del_row(self):
        #1 adding directly a entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'del', 'row', 'John']

        #3 Call your triage function directly
        new_query(fake_args, self.cur)
        
        #4 test reading
        result = read(self.cur)

        #5 assert the result matches
        self.assertEqual(len(result),0)

    def test_new_query_out_of_date(self):
    
        #1 adding directly a few entries
        add_entry('John','2026-01-01',10, self.cur)
        add_entry('Pierre','2026-01-03',300, self.cur)
        add_entry('Luigi','2026-12-05',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'due']
        
        #3 test reading
        result = new_query(fake_args, self.cur)

        #4 assert the result matches
        self.assertEqual(len(result),2)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'2026-01-01')
        self.assertEqual(result[0][2],10)
        self.assertEqual(result[1][0],'Pierre')
        self.assertEqual(result[1][1],'2026-01-03')
        self.assertEqual(result[1][2],300)

    def test_new_query_import_csv(self):
        # 1. An empty fake file in RAM:
        with open("temp.csv", "w", newline="") as f:
            f.write("lead_name,last_contact,days_due\n")
            f.write("John,26-01-01,10\n")

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'import', 'temp.csv']
        
        #3 test reading
        result = new_query(fake_args, self.cur)
        
        #4 we check if it was imported correctly(probably will get appended to our current file not replace it)
        result = read(self.cur)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(result[0][2],10)

    def test_new_query_export_csv(self):

        #1 we add a test entry
        add_entry('John','26-01-01',10, self.cur)

        #2 Simulate the command: python3 main.py add John 2026-01-01 10
        fake_args = ['main.py', 'export', 'temp.csv']
        
        #3 test reading
        result = new_query(fake_args, self.cur)

        #4 we check our exported file and we make check it
        with open("temp.csv", "r", newline="") as f:
            result = list(csv.reader(f))
            print(f'result is : {result}')

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0],'John')
        self.assertEqual(result[0][1],'26-01-01')
        self.assertEqual(int(result[0][2]),10)
    