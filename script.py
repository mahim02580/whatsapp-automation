import os
import pywhatkit as kit
import pandas as pd
import time
from dotenv import load_dotenv

load_dotenv()

print("Starting...")
try:
    print("Reading Message...")
    with open(os.getenv("MESSAGE_FILE_PATH"), encoding="utf-8") as msg_file:
        msg = msg_file.read()
except FileNotFoundError:
    raise SystemExit("Mail File Not found!")
except Exception as e:
    raise SystemExit(f"Error reading message: {e}")

try:
    print("Reading Numbers...")
    data = pd.read_excel(os.getenv("NUMBERS_FILE_PATH"))
except FileNotFoundError:
    raise SystemExit("Numbers File Not found!")
except Exception as e:
    raise SystemExit(f"Error reading data: {e}")


for number in data["Numbers"]:
    try:
        kit.sendwhatmsg_instantly(f"+{number}", msg)
        print("Sent ->", number)
        time.sleep(5)   # wait to avoid blocking
    except Exception as e:
        print("Failed ->", number, e)

print("✔️ Done")