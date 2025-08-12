# Project Name  
Exercise Logger

# Description  
This project is a Python-based application that takes exercise information from the user, retrieves exercise details (duration, calories) via the Nutritionix API, and stores this data in Google Sheets.

# Features  
- Takes exercise input from the user in natural language.  
- Sends requests to Nutritionix API to get exercise duration and calories burned.  
- Sends this data along with date and time to a Google Sheet via Google Sheets API.

# Requirements  
- Python 3.x  
- requests library (`pip install requests`)  
- Nutritionix API ID and Key (to be set as environment variables)  
- Google Sheets API URL and Authorization information (to be set as environment variables)

# How to Run  
1. Set the required environment variables:  
   - `nutrition_app_id`  
   - `nutrition_app_key`  
   - `URL_GOOGLE_SHEET`  
   - `Authorization`  
2. Run the Python script.  
3. Enter the type of exercise.  
4. Data will be automatically sent to the Google Sheet.

# Setting Environment Variables  
Example for Linux/MacOS terminal:  
```bash
export nutrition_app_id="YOUR_APP_ID"
export nutrition_app_key="YOUR_APP_KEY"
export URL_GOOGLE_SHEET="YOUR_GOOGLE_SHEET_URL"
export Authorization="YOUR_AUTHORIZATION_HEADER"
```

Example for Windows Powershell:  
```powershell
setx nutrition_app_id "YOUR_APP_ID"
setx nutrition_app_key "YOUR_APP_KEY"
setx URL_GOOGLE_SHEET "YOUR_GOOGLE_SHEET_URL"
setx Authorization "YOUR_AUTHORIZATION_HEADER"
```

# Sample Output  
```json
{
  "workout": {
    "date": "12/08/2025",
    "time": "11:30:25",
    "exercise": "Running",
    "duration": 30,
    "calories": 250
  }
}
```
