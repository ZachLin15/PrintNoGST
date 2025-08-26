# Install the necessary libraries to read PDF files and export to Excel.
# This command is run once to set up the environment.

# Import required libraries
import PyPDF2
import re
import os
import pandas as pd


def extract_info_from_pdf(pdf_path):
    """
    Extracts the email address and company name from a PDF file.
    Assumes a format similar to the provided invoice where the email
    and company names are in readable text.

    Args:
        pdf_path (str): The file path to the PDF document.

    Returns:
        A dictionary containing the extracted email and company, or None if not found.
    """
    try:
        # Open the PDF file in binary read mode
        with open(pdf_path, 'rb') as file:
            # Create a PDF reader object
            pdf_reader = PyPDF2.PdfReader(file)
            text_content = ""

            # Extract text from all pages of the PDF
            for page in pdf_reader.pages:
                text_content += page.extract_text() or ""

        # Define regular expressions to find the email and company
        # The email regex pattern is robust for most common formats.
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

        # The company name is specifically searched based on the provided PDF format.
        # This part may need adjustment for different PDF layouts.
        company_name_pattern = r'.*Ltd'

        # Search for the email address in the extracted text
        email_match = re.search(email_pattern, text_content)
        email = email_match.group(0) if email_match else None

        # Search for the company name in the extracted text
        company_match = re.search(company_name_pattern, text_content)
        company = company_match.group(0) if company_match else None

        if email and company:
            return {
                "file_name": os.path.basename(pdf_path),
                "email": email,
                "company": company
            }
        else:
            return {
                "file_name": os.path.basename(pdf_path),
                "email": email,
                "company": company
            }


    except Exception as e:
        print(f"An error occurred while processing {pdf_path}: {e}")
        return None


# --- Main script execution ---
# This list will store the results from all processed files.
all_results = []

# Replace with the actual file name from your uploaded folder
file_path = "TI-7973264-4358332-30 NET Aug18 RC_Hotels_(Pte)_Ltd 178882.pdf"

# Check if the file exists and process it
if os.path.exists(file_path):
    print(f"Processing file: {file_path}")
    extracted_data = extract_info_from_pdf(file_path)

    if extracted_data:
        print("\n--- Extraction Successful ---")
        print(f"File: {extracted_data['file_name']}")
        print(f"Email Address: {extracted_data['email']}")
        print(f"Company Name: {extracted_data['company']}")
        print("---------------------------")
        all_results.append(extracted_data)
    else:
        print("\nCould not find the required information in the document.")
else:
    print(f"Error: The file '{file_path}' was not found. Please ensure the path is correct.")

# Example of how to iterate through all PDF files in a folder (uncomment to use)

folder_path = r'C:\Users\leezh\Documents\Aug-25\filtered'  # Replace with the path to your folder
for filename in os.listdir(folder_path):
    if filename.endswith(".pdf"):
        full_path = os.path.join(folder_path, filename)
        print(f"Processing file: {full_path}")
        extracted_data = extract_info_from_pdf(full_path)
        if extracted_data:
            print(f"  Email: {extracted_data['email']}")
            print(f"  Company: {extracted_data['company']}")
            all_results.append(extracted_data)
        else:
            print(f"  Could not extract info from {full_path}")


# Export the collected data to an Excel file
if all_results:
    try:
        df = pd.DataFrame(all_results)
        output_file = "extracted_data.xlsx"
        df.to_excel(output_file, index=False)
        print(f"\nSuccessfully exported data to '{output_file}'")
    except Exception as e:
        print(f"\nAn error occurred while exporting to Excel: {e}")
else:
    print("\nNo data was extracted to export.")
