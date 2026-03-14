import datetime
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Define your time zone here!
# Find your official timezone string here: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
TIME_ZONE = 'America/Denver' 

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/calendar']

def authenticate_calendar():
    """Handles the OAuth2 authentication flow."""
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            # The flow opens a browser for authentication
            creds = flow.run_local_server(port=0)
        
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    return build('calendar', 'v3', credentials=creds)

def get_user_event_details():
    """Prompts the user for event details."""
    
    print("\n--- Event Creation ---")
    summary = input("Enter Event Title (e.g., Team Meeting): ")
    location = input("Enter Location (e.g., Zoom, Office): ")
    description = input("Enter Description: ")
    
    # Get current date for default suggestion
    today = datetime.date.today()
    date_str = input(f"Enter Date (YYYY-MM-DD, default is {today}): ") or today.strftime('%Y-%m-%d')
    
    start_time_str = input("Enter Start Time (HH:MM, e.g., 09:30): ")
    end_time_str = input("Enter End Time (HH:MM, e.g., 10:30): ")

    # Combine date and time into the required RFC3339 format
    start_datetime = f'{date_str}T{start_time_str}:00'
    end_datetime = f'{date_str}T{end_time_str}:00'

    # Build the event body dictionary
    event = {
        'summary': summary,
        'location': location,
        'description': description,
        'start': {
            'dateTime': start_datetime,
            'timeZone': TIME_ZONE,
        },
        'end': {
            'dateTime': end_datetime,
            'timeZone': TIME_ZONE,
        },
        'reminders': {
            'useDefault': True, # Use default reminders set in Google Calendar
        },
    }
    
    return event

def main():
    service = authenticate_calendar()
    
    # Get the event data from the user
    event_body = get_user_event_details()
    
    # Insert the event
    print("\nAttempting to insert event...")
    try:
        # 'primary' is your default calendar
        event = service.events().insert(calendarId='primary', body=event_body).execute()
        print("\n🎉 Event created successfully!")
        print(f"Title: {event.get('summary')}")
        print(f"View link: {event.get('htmlLink')}")
        
    except Exception as e:
        print(f"An error occurred inserting the event. Check date/time formats: {e}")

if __name__ == '__main__':
    main()