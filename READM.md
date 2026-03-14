Here's how everything was done from start to finish:
1. Layer A - Getting the Data
I used SSH to connect to the challenge server and downloaded the contacts:
sshpass -p 'MtQ5p' ssh hackathon@172.234.124.169 "cat /opt/pahappa/challenge/contacts.csv"
This gave us the raw CSV file with 50 records containing intentional issues (bad phones, missing names, duplicates).
2. Layer B - Processing the Data
I wrote a Python script that:
1. Reads the CSV - parses each row
2. Validates phone numbers - checks if they start with '256', have 12 digits, no letters
3. Checks names - ensures name is not empty
4. Removes duplicates - uses a set to track seen phones, keeps first occurrence
5. Generates output - creates text file with messages + JSON for dashboard
The script produced:
- output_group1.txt - personalized messages + summary
- output.json - structured data for the web dashboard
3. Layer C - Displaying Results
I created an HTML file that:
- Uses JavaScript to fetch output.json
- Populates statistics cards (50 processed, 33 valid, etc.)
- Builds a table with all the messages
- Styled with CSS (no gradients as you requested)
4. Running Everything
The HTTP server serves all files:
python3 -m http.server 8000
Dashboard loads at: http://localhost:8000/dashboard.html
