# Lead Manager

Lead Manager is a small python project which intent is to manage leads through a SQLite database. My intent was to make a small CRM with no use in enterprise but which could be used by freelancers to keep track of clients.

`features`
* Edit the database from CLI, adding columns and entries
* Through resend can notify you via email of the out of date leads, it's not automated but below in usage there is an example of how to automate it on mac with cron

## Installation

You can clone the repository and with a few dependencies you will be able to use it through CLI

`Requirements`
* python3
* resend
* dotenv
* sqlite3

## Usage

```python terminal

python3 main.py <add> <lead_name> <last_contact> <days_due>
python3 main.py <add> <col> <column_name>

python3 main.py <edit> <days/date> <lead_name> <new_date/new_days_due> - to edit last_contact/days_due
        
python3 main.py <del> <col/row> <name> - to remove a column/row

python3 main.py <due> to know which leads are out of date

python3 main.py <mail> to receive a mail of the out of date leads,
the email is hardcoded but you can change it from a .env folder as per documentation

python3 main.py <import/export> <filepath> to import/export a csv file of the database
to import make sure that the columns of the csv match the ones you have in here

Make sure last_contact is YYYY-MM-DD with zero padding for single digit numbers

python3 main.py <help> to see usage again


## roadmap

At the moment the edit is available of only days and date value but I want to make it possible to edit every column you may make


## Contributing

Pull requests are welcome. For major changes, please open an issue first
to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)