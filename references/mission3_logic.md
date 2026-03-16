# Mission 3: Coding the Trading Logic (The Brain) 🧠

It's time to give your bot a brain! We will use the official `pyupbit` library to check prices and execute trades securely.

*Agent Instruction:* Based on the user's choice in Mission 2 (Option A or B), you will provide them with the correct Python code. 

**If they chose Option A (RSI):**
1. Read the contents of `assets/quant_agent_rsi.py` using the `read` tool.
2. Provide the code to the user and tell them to save it as `quant_agent.py`.
3. Briefly explain that it checks the RSI of 10 different coins every minute.

**If they chose Option B (Volatility Breakout):**
1. Read the contents of `assets/quant_agent_volatility.py` using the `read` tool.
2. Provide the code to the user and tell them to save it as `quant_agent.py`.
3. Briefly explain that it checks if Bitcoin breaks the target price and sells at 8:59 AM.

*Agent Instruction:* After providing the code, ask the user: "Did you save the file as `quant_agent.py`? Once you are done, type `run mission 4` to set up Telegram alerts and deploy it!"