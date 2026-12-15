import resend
import os
from dotenv import load_dotenv
from datetime import date, timedelta

load_dotenv()

def follow_up_remainder(due_leads):

    # we take the api key and notification email from .env
    RESEND_API_KEY = os.getenv('RESEND_API_KEY')
    NOTIFICATION_EMAIL = os.getenv('NOTIFICATION_EMAIL')
    RECEIVER_EMAIL = os.getenv('RECEIVER_EMAIL')

    resend.api_key = RESEND_API_KEY
    today_date = date.today()

    formatted_due_leads = []

    for lead in due_leads: 
        # we get the last contact date and we convert it to datetime
        last_contact = date.fromisoformat(lead[1])
        
        # then we make the due date summing it with the days_due field
        due_date = last_contact + timedelta(days=int(lead[2]))
        
        formatted_due_leads.append(f"""The lead: {lead[0]}<br>
        last followed up on the: {lead[1]}<br>
        was due to a follow up on the: {due_date}<br>""")

    joined_due_leads = ''.join(formatted_due_leads)
    # we process the out of date leads for the email body

    result = resend.Emails.send({
        "from": NOTIFICATION_EMAIL,
        "to": RECEIVER_EMAIL,
        "subject": f"Leads due on the {today_date}",
        "html": f"""<p>Hey there :),\n
The leads currently due are as follows:</p>\n
\n
<p>{joined_due_leads}</p>
\n
<p>Make sure to contact them asap or to update the database</p>
\n
<p>Good luck in your search :)</p>
\n
<p>Many Thanks,</p>
<p>Lead Manager</p>
"""})
