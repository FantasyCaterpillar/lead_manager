# Lead Manager

Lead Manager is a small python project which intent is to manage leads through a SQLite database. My intent was to make a small CRM with no use in enterprise but which could be used by freelancers to keep track of clients.

## Features
* Edit the database from CLI, adding columns and entries
* Through resend can notify you via email of the out of date leads, it's not automated but below in automating reminders there is an example of how to automate it on mac with launchd

## Automating reminders
The mail command can be run on a schedule on macOS through launchd(supported natively) below is the .plist to store in the library of the desired user

remember that paths must be absolute


``` bash
launchctl load ~/Library/LaunchAgents/<file>.plist
launchctl unload ~/Library/LaunchAgents/<file>.plist
```

Launchd example to be saved in ~/Library/LaunchAgents/

```xml 
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
    <dict>
        <key>Label</key>
        <string>lead_manager_emails</string>
        <key>WorkingDirectory</key>
		<string>/path/to/project</string>
		<key>ProgramArguments</key>
		<array>
    		<string>/path/to/.venv/bin/python</string>
			<string>main.py</string>
			<string>mail</string>
		</array>
        <key>StartCalendarInterval</key>
		<dict>
			<key>Hour</key>
			<integer>9</integer>
			<key>Minute</key>
			<integer>0</integer>
		</dict>
		<key>StandardOutPath</key>
		<string>/tmp/lead_manager.log</string>
		<key>StandardErrorPath</key>
		<string>/tmp/lead_manager.err</string>
    </dict>
</plist>
```

## Installation

You can clone the repository and with a few dependencies you will be able to use it through CLI

### Setup

* Create a venv environment (python3 -m venv .venv && source .venv/bin/activate)
* install the required packages(detailed below)
* cp .env.example .env

### Requirements
* resend
* python-dotenv
-> pip install resend python-dotenv

## Usage

```bash
#Make sure last_contact is YYYY-MM-DD with zero padding for single digit numbers

python3 main.py add lead_name last_contact days_due
python3 main.py add col <column_name> # to add a column to the db

python3 main.py edit days/date lead_name <new_date/new_days_due> # to edit last_contact/days_due
        
python3 main.py del col/row <name> # to remove a column/row with the chosen name

python3 main.py due # to know which leads are out of date

python3 main.py mail # to receive a mail of the out of date leads,
# you can change the API key and the sender/receiver emails from .env, there is an example .env file in the repo

python3 main.py import/export <filepath> # to import/export a csv file of the database
# to import make sure that the columns of the csv match the ones you have in here

python3 main.py help #to see usage again
```

## Running Tests
* ./test.sh -> it sits in the repo root, so make sure you're running it from the right place

## Roadmap

At the moment the edit is available of only days and date value but I want to make it possible to edit every column you may make with the add col command


## Contributing

Pull requests are welcome. For major changes, please open an issue first
to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

[MIT](https://github.com/FantasyCaterpillar/lead_manager/blob/main/LICENSE)