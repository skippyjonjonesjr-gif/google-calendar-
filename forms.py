import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# --- Configuration ---
# 1. The ID of your Google Form (from the URL)
FORM_ID = '1nOEn9XMxKfL6JDAqMv5g4IyCkCE6BZCcDhxxDp701is'

# 2. Define the scope needed for reading the form structure (and responses)
SCOPES = ['https://www.googleapis.com/auth/forms.responses.readonly']

# 3. Path to your downloaded credentials file
CREDENTIALS_FILE = 'forms_credentials.json'

def get_form_structure():
    creds = None
    
    # 1. Handle Token Storage (for future use)
    # The 'token.json' file stores the user's access and refresh tokens, 
    # and is created automatically after the first successful authorization.
    if os.path.exists('token.json'):
        from google.oauth2.credentials import Credentials
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # 2. If no valid token, initiate the OAuth flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # This will open a browser window for you to log in and grant permission
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # 3. Build the Forms API service object
    service = build('forms', 'v1', credentials=creds)

    # 4. --- EXECUTE forms.get ---
    try:
        form_metadata = service.forms().get(formId=FORM_ID).execute()
        
        print("Successfully retrieved form structure!")
        # Print the relevant parts of the structure to find the questionId
        for item in form_metadata.get('items', []):
            print(f"Item Title: {item.get('title')}, Item ID: {item.get('itemId')}")
            if 'questionItem' in item:
                 # The unique ID for the question itself
                print(f"  Question ID: {item['questionItem']['question']['questionId']}") 
                
        return form_metadata

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == '__main__':
    get_form_structure()