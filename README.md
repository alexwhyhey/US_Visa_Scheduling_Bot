# The Telegram Bot For Seeking An Available Appointment (US Visa Applying)


> [!NOTE]
> This repository contains the outdated version 1.0. A newer version 2.0 is now available and does not require ChromeDriver installed.

### Steps you should take before run this code:
1. Download Chrome AND ChromeDriver. They should have matching version
2. Create ".env" file in directory where "main.py" file is stored
3. Fill in ".env" file with essential credentials

### Essential credentials:
- SCHEDULER_LOGIN
- SCHEDULER_PASSWORD
- GROUP_ID
- USER_ID
- TELEGRAM_CHAT_ID
- TELEGRAM_BOT_TOKEN
- DRIVER_PATH

### Example of ```.env``` file:
```
# ais.usvisa-info.com data
SCHEDULER_LOGIN=login@example.com 
SCHEDULER_PASSWORD=secure_password
GROUP_ID=12345
USER_ID=123456789
# end

# assistent data. Do not know why I add function for calling assistent...
TELEGRAM_CHAT_ID=0123456789
# end

TELEGRAM_BOT_TOKEN=0000:telegram_bot_token_from_father_bot
DRIVER_PATH=/path/to/chromedriver
```

That's all. Enjoy!
