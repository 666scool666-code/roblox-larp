# Avatar server setup (on your PC)

You need this for "Copy" and for putting shop items on your avatar. It runs on your PC and your phone reaches it through a free Cloudflare tunnel.

## One-time setup

1. Install Python 3 from python.org (tick "Add to PATH").
2. Open a terminal in the `server` folder and run: `pip install numpy`
3. Install cloudflared. Windows: `winget install Cloudflare.cloudflared`  Mac: `brew install cloudflared`
4. Make a **separate Roblox account** just for this (not your main).
   Log in on a PC browser -> F12 -> Application (Chrome) -> Cookies -> roblox.com -> copy the value of `.ROBLOSECURITY`.
   Paste it into a new file `server/cookie.txt` (only the value, one line).
   Treat this cookie like a password. Never share it or upload `cookie.txt` to GitHub.

## Every time

1. In the `server` folder run: `python run.py`
2. It prints an address like `https://something.trycloudflare.com/blox-api/xxxx` (and copies it).
3. On the iPhone: Edit — Profile -> Avatar server -> paste -> **Test**. It should say Connected.
4. Keep the window open while you use the app. The address changes on every start, so paste the new one each time.

## Notes

- Roblox only draws a few new outfits per hour. When the limit is used up, the app shows a "try again in X min" message.
- If the app says the login expired, copy a fresh `.ROBLOSECURITY` into `cookie.txt` and restart.
