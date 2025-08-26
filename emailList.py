# Import the necessary libraries
import smtplib
from email.message import EmailMessage
import os
import pandas as pd


def send_email(to_address, subject, body):
    """
    Sends an email using the provided recipient, subject, and body.

    Args:
        to_address (str): The recipient's email address.
        subject (str): The subject line of the email.
        body (str): The main content of the email.
    """
    # Your email credentials
    sender_email = "admin1@lshworld.com"  # The specified sender email address
    password = 'dpvqmxwsrxvxmbvr'  # Replace with your email password or app password

    # Create the email message
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = to_address
    msg['Cc'] = "zhenglin@limsianghuat.com"

    msg.set_content(body)

    try:
        # Connect to the SMTP server (for Gmail, the address and port are below)
        # You may need to change this depending on your email provider.
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, password)
            smtp.send_message(msg)
        print(f"\nEmail successfully sent to {to_address}")
    except Exception as e:
        print(f"\nAn error occurred while sending the email to {to_address}: {e}")


# --- Main script execution ---
# This part assumes you have already run the previous script and have a file like 'extracted_data.xlsx'
extracted_file = "extracted_data.xlsx"

if os.path.exists(extracted_file):
    try:
        # Read the Excel file into a pandas DataFrame
        df = pd.read_excel(extracted_file)

        # Iterate through each row in the DataFrame
        for index, row in df.iterrows():
            customer_email = row['email']
            customer_company = row['company']

            # Customize the subject and body of the email
            email_subject = f"Updated Invoice for {customer_company}"
            email_body = f"""Dear Sir/Madam,

Please find the updated invoice for your recent order which now includes the Goods and Services Tax (GST).

We sincerely apologize for this inconvenience and thank you for your understanding. 

This is an automated email.

Best regards,
Lim Siang Huat Pte Ltd"""

            # Call the function to send the email
            send_email(customer_email, email_subject, email_body)

    except Exception as e:
        print(f"\nError reading the Excel file or sending emails: {e}")
else:
    print(f"Error: The file '{extracted_file}' was not found. Please ensure the path is correct.")

