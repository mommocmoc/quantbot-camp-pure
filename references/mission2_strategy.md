# Mission 2: Choose Your Quant Strategy 🎯

Now that our environment is ready, we need to decide *how* our bot will trade. I have prepared two famous and effective strategies for you. 

*Agent Instruction:* Present the two options below to the user clearly. Ask them to choose either Option A or Option B.

### Option A: The RSI Swing Strategy (Active & Dynamic)
This strategy uses the Relative Strength Index (RSI). It's great if you want to see your bot actively buying the dip and selling the peaks throughout the day.
- **Buy Logic:** When people panic and RSI drops below 30 (oversold), buy $10 worth of multiple coins.
- **Sell Logic:** When the market recovers and RSI goes above 70 (overbought), sell for a profit.
- **Best for:** Small investments, high-action showcase, trading volatile altcoins.

### Option B: Volatility Breakout Strategy (Safe & Classic)
This is a famous strategy invented by Larry Williams. It's safer and less noisy.
- **Buy Logic:** Calculate a "target price" every morning based on yesterday's volatility. If the price breaks through that target, go ALL IN.
- **Sell Logic:** Sell everything precisely at 8:59 AM the next day to avoid overnight risk.
- **Best for:** Larger investments, steady compounding, trading Bitcoin/Ethereum.

*Agent Instruction:* Wait for the user to type "A" or "B". 
- If they choose A, remember to use `assets/quant_agent_rsi.py` in Mission 3.
- If they choose B, remember to use `assets/quant_agent_volatility.py` in Mission 3.
Once they choose, say: "Great choice! Type `run mission 3` to get the code for your strategy."