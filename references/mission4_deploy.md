# Mission 4: Telegram Alerts & 24/7 Deployment 🚀

A trading bot isn't complete unless it messages you when it makes money!

## Step 4.1: Telegram Bot Token & Chat ID

*Agent Instruction:* Guide the user to create a Telegram Bot.
1. Talk to `@BotFather` on Telegram.
2. Send `/newbot` and follow the steps to get your **Bot Token**.
3. Talk to `@userinfobot` to get your numeric **Chat ID**.
4. Important: Open your new bot's chat and press **Start** so it has permission to message you.

Set the environment variables in your terminal:
```bash
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"
```

## Step 4.2: Final Test Run

Let's do a dry run in the terminal to make sure everything connects.

*Agent Instruction:* Tell the user to run:
```bash
python3 quant_agent.py
```
They should receive a "Bot Started" message on Telegram! If they do, they can stop it (Ctrl+C).

## Step 4.3: 24/7 Deployment with PM2

We don't want the bot to stop when we close the terminal. We will use a process manager called `pm2`.

*Agent Instruction:* Tell the user to run:
```bash
npm install -g pm2
pm2 start quant_agent.py --name "quantbot" --interpreter python3
pm2 save
```

🎉 **Congratulations!** 
The user now has a fully autonomous, 24/7 crypto trading bot running purely on Python and the Upbit API. 

*Agent Instruction:* Celebrate the win with the user! Tell them they have successfully completed the Pure Python QuantBot Camp.