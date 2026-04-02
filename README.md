# Lisn.dev Support Bot

Telegram support bot for Lisn.dev customers.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your bot token
```

3. Run the bot:
```bash
python bot.py
```

## Commands

- `/start` - Welcome message and introduction
- `/help` - Show available commands
- `/pricing` - View pricing plans
- `/docs` - Access documentation
- `/contact` - Contact support team

## Environment Variables

- `BOT_TOKEN` - Telegram Bot API token from @BotFather
