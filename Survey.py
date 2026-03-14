# Import necessary libraries (e.g., google-api-python-client, httplib2, oauth2client)

FORM_ID = '1nOEn9XMxKfL6JDAqMv5g4IyCkCE6BZCcDhxxDp701is' # Get this from the Form URL
QUESTION_ID = 'YOUR_QUESTION_ID' # Get this by calling forms.get first

# 1. Initialize API service and authenticate (using your OAuth credentials)
# ...

# 2. Call the API to list all responses
response = service.forms().responses().list(formId=FORM_ID).execute()
all_short_answers = []

# 3. Process the retrieved responses
for form_response in response.get('responses', []):
    answers = form_response.get('answers', {})
    
    # Check if the question ID is in the answers for this response
    if QUESTION_ID in answers:
        answer_data = answers[QUESTION_ID].get('textAnswers')
        
        # Short answer questions have a 'value' in the textAnswers array
        if answer_data and answer_data.get('answers'):
            short_answer_text = answer_data['answers'][0].get('value')
            all_short_answers.append(short_answer_text)

# 4. Write the collected answers to a file
with open('form_responses.txt', 'w') as f:
    for answer in all_short_answers:
        f.write(f"{answer}\n")

print(f"Successfully wrote {len(all_short_answers)} short answers to form_responses.txt")