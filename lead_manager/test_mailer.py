import unittest
import os
from mailer import *
from unittest.mock import patch

class Test_mailer(unittest.TestCase):

    def test_emailer_email(self):

        # we make our mock overdue leads
        test_overdue_leads = [('Alice','2026-01-01',10),('Bob','2026-02-15',30),('Charlie','2026-03-01',5),('Giuseppe','2026-12-13',5)]

        # The patch replaces function sending the email with mock_send
        with patch('resend.Emails.send') as mock_send:
            # we call our function with our fake leads
            follow_up_remainder(test_overdue_leads)

        #then we check if the function was called, and the content of what we sent
            mock_send.assert_called_once()

            sent_payload = mock_send.call_args[0][0]
            self.assertIn('Hey there :)',sent_payload["html"])
            self.assertIn('The lead: Alice', sent_payload["html"])
            self.assertIn('last followed up on the: 2026-01-01', sent_payload["html"])
            self.assertIn('was due to a follow up on the: 2026-01-11', sent_payload["html"])
            self.assertIn('The lead: Bob', sent_payload["html"])
            self.assertIn('last followed up on the: 2026-02-15', sent_payload["html"])
            self.assertIn('was due to a follow up on the: 2026-03-17', sent_payload["html"])
            self.assertIn('The lead: Charlie', sent_payload["html"])
            self.assertIn('last followed up on the: 2026-03-01', sent_payload["html"])
            self.assertIn('was due to a follow up on the: 2026-03-06', sent_payload["html"])
            