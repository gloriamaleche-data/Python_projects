# Workout Tracker – Exercise Logging Automation

A Python-based workout tracking application that uses the **Nutritionix API** to interpret natural-language exercise descriptions and retrieve workout information, then automatically logs the results into a **Google Sheets spreadsheet** using Sheety.

Instead of manually recording workouts, users can describe their exercise in plain English and have the application retrieve and record the relevant workout details.

## ✨ Features

- **Natural Language Exercise Input:** Describe your workout in everyday language (e.g., "I ran for 30 minutes" or "I cycled for 45 minutes").
- **Exercise Data Retrieval:** Uses the Nutritionix API to identify exercises and retrieve their duration and estimated calorie expenditure.
- **Automated Workout Logging:** Integrates with Sheety to send workout records to a connected Google Sheets spreadsheet.
- **Automatic Date and Time Tracking:** Records the date and time each workout is submitted.
- **Environment Variable Management:** Uses `python-dotenv` to securely load API credentials and endpoint configurations.

## ⚙️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Requests | Sending HTTP requests to external APIs |
| Nutritionix API | Natural-language exercise recognition and calorie estimation |
| Sheety API | Connecting Python to Google Sheets |
| Google Sheets | Storing workout records |
| python-dotenv | Managing environment variables |
| datetime | Generating workout dates and timestamps |

## 🔄 How It Works

The application follows a simple API integration workflow:

1. **User Input:** The user describes the exercise performed.
2. **Nutritionix API Request:** Python sends the exercise description, alongside user information (weight, height, age, and gender), to the Nutritionix API.
3. **Response Processing:** The application extracts the exercise name, duration, and estimated calories burned from the API response.
4. **Date and Time Generation:** Python generates the current date and time.
5. **Google Sheets Integration:** The workout information is sent to Sheety through a POST request.
6. **Data Storage:** Sheety adds the workout record to the connected Google Sheets spreadsheet.

### Data Flow

`User Input → Python → Nutritionix API → Response Processing → Sheety API → Google Sheets`

## 📊 Data Recorded

Each workout entry contains the following information:

| Field | Description |
|---|---|
| Date | Date the workout was logged |
| Time | Time the workout was logged |
| Exercise | Identified exercise name |
| Duration | Exercise duration in minutes |
| Calories | Estimated calories burned |

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd <project-folder>
```

### 2. Install Dependencies

```bash
pip install requests python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the project's root directory and add your API credentials and endpoints:

```env
APP_ID=your_nutritionix_app_id
API_KEY=your_nutritionix_api_key
NUTRI_ENDPOINT=your_nutritionix_endpoint

SHEETY_ENDPOINT=your_sheety_endpoint
BEARER_AUTH=your_sheety_bearer_token
```

Replace the placeholder values with your actual credentials and API endpoints.

**Important:** Keep your `.env` file private. Do not upload API keys, access tokens, or other credentials to GitHub.

### 4. Run the Application

```bash
python main.py
```

When prompted, enter a description of the exercise you performed.

The application will retrieve the exercise information and submit the workout record to your connected Google Sheets spreadsheet.

## 🔐 Security

API credentials are stored in environment variables rather than being hardcoded into the application.

The `.env` file should be included in `.gitignore` to prevent accidental exposure of sensitive credentials.


## 📚 Project Purpose

This project explores practical Python application development, particularly:

- Working with REST APIs.
- Sending POST requests and handling JSON responses.
- Managing API authentication and request headers.
- Using environment variables for configuration.
- Integrating external services.
- Automating data collection and storage.

It demonstrates how Python can connect different web services to automate an everyday task and reduce manual data entry.