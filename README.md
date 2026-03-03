# ClipSend

ClipSend is a clipboard monitoring tool that automatically sends clipboard content to Telegram. It offers two modes: direct forwarding and AI-powered response generation.

## Features

- **Clipboard Monitoring**: Continuously monitors your clipboard for new content
- **Telegram Integration**: Sends content directly to your Telegram chat
- **AI Processing**: Optional AI-powered response generation using Groq API
- **Multi-Chat Support**: Send messages to multiple Telegram chats simultaneously

## Scripts

### clipboard_to_telegram.py
Monitors your clipboard and forwards any new content directly to your Telegram chat.

### clipboard_ai_telegram.py
Monitors your clipboard, processes the content through Groq AI to generate answers, and sends the AI response to your Telegram chat.

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
   - Copy the `.env` file and add your credentials:
   ```
   TELEGRAM_BOT_API_KEY=your_telegram_bot_api_key
   TELEGRAM_CHAT_IDS=your_chat_id
   GROQ_API_KEY=your_groq_api_key
   ```

## Configuration

### Getting Telegram Bot API Key
1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` and follow the instructions
3. Copy the API key provided

### Getting Telegram Chat ID
1. Send a message to your bot
2. Visit: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
3. Find your chat ID in the response

### Getting Groq API Key
1. Visit [Groq Console](https://console.groq.com)
2. Sign up and generate an API key

## Usage

Run the basic clipboard forwarder:
```bash
python clipboard_to_telegram.py
```

Run the AI-powered version:
```bash
python clipboard_ai_telegram.py
```

Press `Ctrl+C` to stop the script.

## Requirements

- Python 3.7+
- requests
- pyperclip
- groq
- python-dotenv

## License

This project is licensed under the MIT License - see the LICENSE file for details.
