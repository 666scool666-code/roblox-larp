#!/usr/bin/env python3
"""Starts the avatar server and a public tunnel, then prints the address to type into the app."""
import os, re, secrets, shutil, subprocess, sys, threading

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

try:
    import numpy  # noqa: F401
except ImportError:
    sys.exit("numpy is missing. Run:  pip install numpy")

if not os.path.isfile("cookie.txt") or not open("cookie.txt").read().strip():
    sys.exit("Put the .ROBLOSECURITY value of a Roblox account (use an alt!) into cookie.txt first. See SETUP.md.")

cloudflared = shutil.which("cloudflared")
if not cloudflared:
    sys.exit("cloudflared is missing. Windows: winget install Cloudflare.cloudflared   Mac: brew install cloudflared")

if not os.path.isfile("key.txt"):
    open("key.txt", "w").write(secrets.token_urlsafe(18))
key = open("key.txt").read().strip()

tunnel = subprocess.Popen([cloudflared, "tunnel", "--url", "http://127.0.0.1:8766"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
base = None
for line in tunnel.stderr:
    m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", line)
    if m:
        base = m.group(0)
        break
if not base:
    sys.exit("The tunnel didn't start. Check your internet and try again.")
threading.Thread(target=lambda: [None for _ in tunnel.stderr], daemon=True).start()

address = f"{base}/blox-api/{key}"
try:
    if sys.platform == "win32":
        subprocess.run("clip", input=address, text=True)
    elif sys.platform == "darwin":
        subprocess.run("pbcopy", input=address, text=True)
except Exception:
    pass

print("\n" + "=" * 60)
print("Avatar server address (copied if your system allows it):\n")
print("   " + address)
print("\nIn the app: Edit — Profile -> Avatar server -> paste it -> Test.")
print("Keep this window open. Closing it stops the server.")
print("The address changes each time you start this script.")
print("=" * 60 + "\n")

env = dict(os.environ, BLOX_PUBLIC=address, BLOX_KEY_FILE="key.txt")
server = subprocess.Popen([sys.executable, "blox_api.py"], env=env)
try:
    server.wait()
except KeyboardInterrupt:
    pass
finally:
    server.terminate()
    tunnel.terminate()
