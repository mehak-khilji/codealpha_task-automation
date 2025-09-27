import re

def extract_emails(input_file, output_file):

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    with open(input_file, 'r') as file:
        text = file.read()
    
    emails = re.findall(email_pattern, text)
    
    
    unique_emails = set(emails)
    
    with open(output_file, 'w') as file:
        for email in sorted(unique_emails):
            file.write(email + '\n')
    
    print(f"Extracted {len(unique_emails)} unique email(s) to '{output_file}'.")


input_path = 'input.txt' 

output_path = 'emails.txt' 

extract_emails(input_path, output_path)
