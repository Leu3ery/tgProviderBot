# Telegram Provider Bot

Simple Telegram bot for selling Telegram Stars through Mini App.

This bot is used in the [tgProvider](https://github.com/Leu3ery/tgProvider) project - a backend system that enables users to purchase Telegram Stars at a 30% discount using TON cryptocurrency through a Telegram Mini App.

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # for macOS/Linux
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
5. Fill in `.env` with your data:
   - `BOT_TOKEN` - bot token from @BotFather
   - `ADMIN_ID` - your Telegram user ID
   - `IMAGE_URL` - path to photo (e.g., `photo.png`)
   - `MINI_APP_URL` - URL of your Mini App

## Running

```bash
python bot.py
```

## Docker

### Build image:
```bash
docker build -t tg-provider-bot .
```

### Run container:
```bash
docker run -d --name tg-bot --env-file .env tg-provider-bot
```

## Bot Commands

- `/start` - start working with the bot
- `/broadcast` - send broadcast messages (admin only)
