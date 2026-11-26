# US Visa Appointment Availability Bot

## Getting Started

1. Create a `.env` file in the project directory.
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Telegram bot:
   ```bash
   python bot.py
   ```
4. Start the appointment availability checker:
   ```bash
   python main.py
   ```

## Environment Variables

The `.env` file must define the following variables:

- `email`
- `password`
- `user_code`
- `consule_point_code`
- `BOT_TOKEN`
- `CHAT_ID`

## bot.py

The `bot.py` service listens for POST requests on port `5000` and:

1. Receives JSON data in the format `[{"date": "..."}]`.
2. Compares the received date with the date stored in the project file.
3. Checks whether the date is in 2027 or earlier.
4. Sends a Telegram notification when the received date is newer and within the configured date range.

## main.py

The `main.py` process:

1. Initializes a session.
2. Sends requests repeatedly to check available appointment dates using the cookies and CSRF token obtained during initialization.
3. Sends the available dates to port `5000` as JSON in the format `[{"date": "..."}]`.
4. Clears the session and starts initialization again if an error occurs.