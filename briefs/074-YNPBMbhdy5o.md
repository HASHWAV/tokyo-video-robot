# High Quality Order Block Strategy for US30

https://www.youtube.com/watch?v=YNPBMbhdy5o  
Group: US30 2022-24 | Length: 10.7 min | Models: gemini-3.5-flash-lite / gemini-3.5-flash-lite | Analyzed: 2026-12-21

## Check

### 1. What the brief missed (with timestamps)
* **00:03:** She explicitly states that order blocks are most commonly used for **entries** and **take profit areas**.
* **00:06:** She mentions that she has **personal rules** for identifying *high-quality* order blocks.
* **00:27:** She recommends heading to the top timeframe settings and selecting the **line chart** to help determine structure if having a hard time.
* **02:00 & 02:06:** She demonstrates how imbalance candles look (no bodies or wicks directly in front or behind) and shows changing the box color from **pink to green/gray** on TradingView.
* **04:16:** She explicitly states where to place the stop loss: **"safely beneath the OB"**.
* **05:14:** She gives a disclaimer: **"You're not always going to get this perfect OB."**
* **06:55:** She defines the sections of the swing high/low measurement: **"In the top section of this swing high swing low this is a premium area... and in the top the bottom part... is a discounted area"** (note: she misspoke slightly in the audio, saying "top the bottom part" when referring to the bottom).
* **07:08:** She colors the premium section **pink** and the discount section **green**.
* **07:27:** She gives her golden rule: **"Never buy in premium. You're buying at a really expensive price."**
* **07:34:** She uses a real-life shopping analogy: when shopping, you look for deals and discounts for currencies or indices.
* **08:16:** She states the rule for multiple OBs in premium: **"One order block is automatically disqualified because it is in premium. We're automatically going to disqualify this OB."**
* **09:02:** Her rule when multiple valid discount OBs exist with imbalance: **"Always go for the bottom order block."**
* **09:24:** She notes that she had **not backtested** that specific backtest example live before recording ("Let's just see how it plays out, I have not back tested it, let's just check it out").

### 2. What the brief got wrong (with timestamps and corrections)
* **01:36 (Section header & numbering):** The video title shown on screen at 01:36 is **"STEP #3 IDENTIFYING LIQUIDITY"** (the video jumps from Step 1 straight to Step 3 on screen, skipping Step 2 in the text prompt). **Correction:** Note that Step 2 was skipped in the on-screen graphics, jumping directly to Step 3.
* **04:36 (Trade 1 numbers):** The brief states Target P&L amount is `$500.16` and Stop amount is `499.95`. **Correction:** On the chart display (04:36), the Target amount shown is `500.16`, Risk/Reward ratio is `3.15`, and Stop amount is `499.95`.
* **06:06 (Trade 2 timeframe):** The brief states February 1 to March 20, 2024. **Correction:** The chart timeline spans from January 2024 (Jan 15) through March 2024 (March 20).

---

## Corrected brief

### 1. SUMMARY

This video teaches beginner day-traders how to identify and trade order blocks (OBs) using US30 charts, focusing on market structure, liquidity, imbalances, and filtering high-quality OBs. The core lesson is to trade with the trend by targeting high-quality bullish order blocks located in discount areas (never in premium) after a break of structure and liquidity sweep, while ignoring internal or counter-trend OBs.

---

### 2. TRADES SHOWN

**Trade 1:**
- **Date/Time:** March 7–8, 2024 (exact entry time not shown).
- **Instrument:** US30
- **Timeframe:** Higher timeframe structure example (not explicitly stated).
- **Buy/Sell:** Buy (long)
- **Level traded:** Previous high (marked at approx. 40,950).
- **What happened before entry:** Price broke structure upward, leaving behind an imbalance (FVG) and a bullish order block beneath the imbalance candle. Price retested the order block.
- **Entry price:** Entered around the green OB zone (approx. 40,540–40,550).
- **Stop loss price:** Placed safely beneath the OB (approx. 40,400).
- **Take profit price:** Previous high at 40,950.
- **Stop distance:** 130.03 points (0.34%).
- **Risk:Reward:** 3.15 to 1.
- **Result:** Win (target hit at 40,950, profit of +409.50 points / +$500.16).

**Trade 2 (Backtest Example):**
- **Date/Time:** January 15 to March 20, 2024.
- **Instrument:** US30
- **Timeframe:** Not stated.
- **Buy/Sell:** Buy (long)
- **Level traded:** Bottom order block at swing low (discount area).
- **What happened before entry:** Price broke structure upward, leaving multiple OBs and imbalances; price retraced into discount, testing the deepest discount order block at the swing low.
- **Entry price:** Not shown.
- **Stop loss price:** Not shown.
- **Take profit price:** Swing high (premium area).
- **Stop distance / RR:** Not shown numerically.
- **Result:** Win (price tested the bottom order block in discount, then rallied to target).

---

### 3. RULES SHE STATES

*   **Identifying Structure (00:17 - 01:35):** Use the line chart on higher timeframes if struggling to determine structure. In an uptrend, look for higher highs and higher lows without breaking previous lows.
*   **Identifying Liquidity & Imbalances (01:36 - 02:47):** Identify previous highs (buy-side liquidity) and previous lows (sell-side liquidity), as well as imbalance areas (where candle bodies or wicks leave gaps). Price targets these areas.
*   **Selecting Bullish OBs in Uptrends (02:48 - 06:05):**
    *   In an uptrend, only look for bullish order blocks (green/buy setups).
    *   Best OBs are candles that break structure, have imbalance, and are located at swing lows (discount).
    *   *Rule for skipping/ignoring:* In an uptrend, never focus on bearish OBs because that means trading against the trend (05:20).
*   **Filtering Multiple Order Blocks (06:06 - 09:50):**
    *   **Premium vs. Discount:** Never buy in premium (the top section of a swing high/low range, colored pink). Always buy at a discount (the bottom section, colored green).
    *   **External vs. Internal OBs:** Swing low and swing high OBs are *external*; anything in between is *internal* (09:51).
    *   "One order block is automatically disqualified because it is in premium" (08:16).
    *   "Always go for the bottom order block [deeper discount]... price may temporarily reject from this area, but eventually... it will go down to the bottom order block" (09:02).
    *   Internal OBs have a "really high chance that you'll be stopped out" (10:02). Mark internal OBs in gray.

---

### 4. VISUAL DETAILS

*   **00:00:** Hand-drawn diagram of order blocks acting as steps with arrows showing pullbacks/bounces.
*   **00:20 - 01:35:** Line chart on TradingView (US30) with blue line; red freehand circles and arrows highlighting higher highs and higher lows.
*   **01:40 - 04:50:** Candlestick chart (blue/purple candles) with a light blue gradient background. Rectangular zones drawn in pink (previous highs/liquidity) and green/gray (imbalance and order blocks). Risk/reward tool shown in cyan/red with exact P&L and ratio labels (Risk/Reward Ratio: 3.15).
*   **06:06 - 10:20:** Multiple horizontal lines dividing the chart into "Premium" (top section, pink) and "Discount" (bottom section, green). Grey boxes used for internal OBs, green boxes for external/valid discount OBs.

---

### 5. ANYTHING NEW

*   **Order Block (OB):** The institutional candle (often the last down candle before an upward break) that acts as a reaction/entry zone, most commonly used for entries and take profit areas.
*   **Imbalance (FVG):** Areas with no candle bodies or wicks overlapping directly in front or behind, which price tends to return to and fill.
*   **Buy-Side / Sell-Side Liquidity (BSL / SSL):** Pools of stop losses and resting orders located above previous highs (buy-side) and below previous lows (sell-side).
*   **Premium vs. Discount Zones:** The upper half of a swing range (expensive/premium, colored pink) vs. the lower half (cheap/discount, colored green). Buying should only occur in the discount zone.
*   **External vs. Internal OBs:** External OBs sit at major swing highs/lows (high probability); internal OBs sit between swing points (high probability of failure / getting stopped out).

---

### 6. TIMESTAMPS

*   **00:17:** Step 1 – Identifying Structure (using line charts).
*   **01:36:** Step 3 – Identifying Liquidity and Imbalances.
*   **03:00:** Identifying bullish vs. bearish order blocks based on market trend.
*   **04:36:** Placing stop-loss safely beneath the OB and targeting a 3:1+ risk-to-reward ratio at the previous high.
*   **05:20:** Why to avoid bearish OBs during an uptrend.
*   **06:06:** Filtering multiple order blocks (choosing the deepest discount / bottom OB).
*   **09:51:** Defining Internal vs. External order blocks and why internal OBs get disqualified.

---

<details><summary>First-pass brief</summary>

Here is the brief for coaching a beginner day-trader, structured as requested.

---

### 1. SUMMARY

This video teaches how to identify and trade order blocks (OBs) using US30 charts, focusing on market structure, liquidity, and identifying high-quality OBs in an uptrend. The main lesson is to trade with the trend by targeting high-quality bullish order blocks located in discount areas after a break of structure and liquidity sweep, while ignoring internal or counter-trend OBs.

---

### 2. TRADES SHOWN

**Trade 1:**
- **Date/Time:** March 7–8, 2024 (entries and swing points visible on chart; exact entry time not shown).
- **Instrument:** US30
- **Timeframe:** Not explicitly stated for this chart (appears to be a higher timeframe structure example).
- **Buy/Sell:** Buy (long)
- **Level traded:** Previous high (marked at approx. 40,950).
- **What happened before entry:** Price broke structure upward, leaving behind an imbalance (FVG) and a bullish order block beneath the imbalance candle. Price retested the order block.
- **Entry price:** Not shown explicitly as a single price (entered around the green OB zone, approx. 40,540–40,550).
- **Stop loss price:** Placed safely beneath the OB (approx. 40,400).
- **Take profit price:** Previous high at 40,950.
- **Stop distance:** 130.03 points (0.34%).
- **Risk:Reward:** 3.15 to 1 (shown on chart as 3.15).
- **Result:** Win (target hit at 40,950, profit of +409.50 points / +$500.16).

**Trade 2 (Backtest Example):**
- **Date/Time:** February 1 to March 20, 2024.
- **Instrument:** US30
- **Timeframe:** Not stated.
- **Buy/Sell:** Buy (long)
- **Level traded:** Bottom order block at swing low (discount area).
- **What happened before entry:** Price broke structure upward, leaving multiple OBs, imbalance, and retested the deepest discount order block (swing low).
- **Entry price:** Not shown.
- **Stop loss price:** Not shown.
- **Take profit price:** Swing high (premium area).
- **Stop distance / RR:** Not shown numerically.
- **Result:** Win (price moved down to the bottom order block in discount, then rallied to target).

---

### 3. RULES SHE STATES

*   **Identifying Structure (00:17 - 01:35):** Use the line chart on higher timeframes if struggling to determine structure. In an uptrend, look for higher highs and higher lows without breaking previous lows.
*   **Identifying Liquidity (01:36 - 02:47):** Identify previous highs (buy-side liquidity) and previous lows (sell-side liquidity), as well as imbalance areas (where candle bodies or wicks leave gaps). Price targets these areas.
*   **Selecting Bullish OBs in Uptrends (02:48 - 06:05):**
    *   In an uptrend, only look for bullish order blocks (green/buy setups).
    *   Best OBs are candles that break structure, have imbalance, and are located at swing lows (discount).
    *   *Rule for skipping/ignoring:* "In an uptrend you don't want to focus on a bearish OB" (05:20). Trading bearish OBs in an uptrend means trading against the trend.
*   **Filtering Multiple Order Blocks (06:06 - 09:50):**
    *   **External vs. Internal OBs:** Swing low and swing high OBs are *external*; anything in between is *internal* (09:51).
    *   "One order block is automatically disqualified because it is in premium" (08:16).
    *   "Always go for the bottom order block [deeper discount]... price may temporarily reject from this area, but eventually... it will go down to the bottom order block" (09:00).
    *   Internal OBs have a "really high chance that you'll be stopped out" (10:02). Mark internal OBs in gray.

---

### 4. VISUAL DETAILS

*   **00:00:** Hand-drawn diagram of order blocks acting as steps with arrows showing pullbacks/bounces.
*   **00:20 - 01:35:** Line chart on TradingView (US30) with blue line; red freehand circles and arrows highlighting higher highs and higher lows.
*   **01:40 - 04:50:** Candlestick chart (blue/purple candles) with a light blue gradient background. Rectangular zones drawn in pink (previous highs/liquidity) and green/gray (imbalance and order blocks). Risk/reward tool shown in cyan/red with exact P&L and ratio labels (e.g., Risk/Reward Ratio: 3.15).
*   **06:06 - 10:20:** Multiple horizontal lines dividing the chart into "Premium" (top section, pink) and "Discount" (bottom section, green). Grey boxes used for internal OBs, green boxes for external/valid discount OBs.

---

### 5. ANYTHING NEW

*   **Order Block (OB):** The institutional candle (often the last down candle before an upward break) that acts as a reaction/entry zone.
*   **Imbalance (FVG):** Areas with no candle bodies or wicks overlapping directly in front or behind, which price tends to return to and fill.
*   **Buy-Side / Sell-Side Liquidity (BSL / SSL):** Pools of stop losses and resting orders located above previous highs (buy-side) and below previous lows (sell-side).
*   **Premium vs. Discount Zones:** The upper half of a swing range (expensive/premium) vs. the lower half (cheap/discount). Buying should only occur in the discount zone.
*   **External vs. Internal OBs:** External OBs sit at major swing highs/lows (high probability); internal OBs sit between swing points (high probability of failure / getting stopped out).

---

### 6. TIMESTAMPS

*   **00:17:** Step 1 – Identifying Structure (using line charts).
*   **01:36:** Step 3 – Identifying Liquidity and Imbalances.
*   **03:00:** Identifying bullish vs. bearish order blocks based on market trend.
*   **04:36:** Placing stop-loss beneath the OB and targeting a 3:1+ risk-to-reward ratio at the previous high.
*   **05:20:** Why to avoid bearish OBs during an uptrend.
*   **06:06:** Filtering multiple order blocks (choosing the deepest discount / bottom OB).
*   **09:51:** Defining Internal vs. External order blocks and why internal OBs get disqualified.

</details>
