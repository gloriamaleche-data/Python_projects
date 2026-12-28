# Amazon Price Tracker

A Python project that automatically checks the price of a specified Amazon product against a predefined target price. When the current price drops below the target, the program sends an email notification to alert the user.

## Features

- Fetches product information from Amazon using `requests`.
- Uses BeautifulSoup to parse the HTML and extract product details.
- Compares the current product price against a user-defined target price.
- Sends automated email notifications when the price drops below the target.
- Uses environment variables to securely store email credentials and configuration details.

## Technologies Used

- **Python**
- **Requests** – Fetches the Amazon product page.
- **BeautifulSoup** – Parses HTML and extracts product information.
- **smtplib** – Handles SMTP email delivery.
- **EmailMessage** – Creates and formats email messages.
- **os** – Accesses environment variables.
- **python-dotenv** – Loads environment variables from a `.env` file.

## Setup and Installation

1. Clone this repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd amazon-price-tracker
   ```

3. Install the required dependencies:

   ```bash
   pip install requests beautifulsoup4 python-dotenv
   ```

4. Create a `.env` file in the project directory and add your configuration:

   ```env
   EMAIL=your_email@gmail.com
   APP_PASS=your_google_app_password
   ```

5. Configure the product URL and target price in the project.

6. Run the program:

   ```bash
   python main.py
   ```

## How It Works

1. The program sends an HTTP request to the specified Amazon product page.
2. BeautifulSoup parses the returned HTML to extract the product title and current price.
3. The extracted price is compared against the predefined target price.
4. If the current price is lower than the target, an email notification is generated and sent through Gmail's SMTP server.
5. The notification includes the product title, current price, and a link to the product page.

## Security

Email credentials are stored in a `.env` file rather than hardcoded into the source code.

**Important:** Add `.env` to `.gitignore` to prevent sensitive credentials from being uploaded to GitHub.

## Future Improvements

- Track multiple products simultaneously.
- Store historical prices and monitor price trends.
- Schedule automatic checks at regular intervals.
- Add price history visualizations.