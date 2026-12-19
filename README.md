# Tokyo Video Robot

Every night GitHub runs `robot.py`: Gemini watches the next ~10 Tokyo The Trader US30 videos twice (brief, then a check against the video) and saves them in `briefs/`. Progress is in `state.json`. Needs one secret: `GEMINI_API_KEY`.
