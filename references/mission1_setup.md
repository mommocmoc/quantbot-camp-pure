# Mission 1: Environment Setup & API Keys 🔑

Welcome to Mission 1! Before we write any code, we need to gather our tools and get permission to access the market. We will use the official Python library `pyupbit` to communicate with the exchange.

## Step 1.1: Install Python Libraries

*Agent Instruction:* Tell the user to open their terminal and run the following command to install the required libraries:

```bash
pip install pyupbit pandas requests
```

## Step 1.2: Get Upbit API Keys

To trade autonomously, your bot needs its own "ID card" and "Password" for Upbit.

1. Log in to [Upbit](https://upbit.com).
2. Go to **My Page (마이페이지) -> Open API Management (Open API 관리)**.
3. Select the permissions: **Read (조회)** and **Order (주문)**.
4. **Important:** Enter the IP address of the machine that will run the bot. If you are running it here, find your IP by running `curl -s https://api.ipify.org` in your terminal.
5. Issue the keys. You will get an **Access Key** and a **Secret Key**.

*Agent Instruction:* Tell the user how to find their IP if they need help, and ask them to type "Done" when they have their keys ready. Do NOT ask them to paste their keys in the chat!

## Step 1.3: Set Environment Variables

We must keep these keys safe. We will save them as environment variables so our Python code can read them without hardcoding them into the files.

*Agent Instruction:* When the user is ready, instruct them to open their terminal and run the following (or you can create a `.env` file for them if they prefer):

```bash
export UPBIT_ACCESS_KEY="your_access_key_here"
export UPBIT_SECRET_KEY="your_secret_key_here"
```

Ask the user: "Are your environment variables set? Let me know, and we'll move to Mission 2 to choose your strategy!"