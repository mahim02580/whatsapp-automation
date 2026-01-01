# 📩 WhatsApp Automation (Python)

This Python script automates sending WhatsApp messages to multiple numbers using `pywhatkit`.  
It reads a **message text file** and a list of **phone numbers from an Excel sheet**, then sends the message instantly to each recipient — one by one.

---

## 🚀 Features
- Bulk WhatsApp message sending
- Uses `.env` configuration for paths 🛠️
- Reads numbers from Excel file
- UTF-8 support for any language message
- Simple to run — no UI interaction required
- Logs each success or failure

---

## 📦 Requirements

Make sure Python **3.10+** is installed.

Install dependencies:
`pip install -r requirements.txt`

### 📂 Required Files
* .env -> Stores environment variables
* message.txt	-> Your message content
* numbers.xlsx -> Excel file containing column 'Numbers'

##### 🧾 .env Example

Create a .env file in the same folder and copy the following code:

MESSAGE_FILE_PATH=message.txt
NUMBERS_FILE_PATH=numbers.xlsx

##### 🗂 Excel Format Example

* Check demo_numbers.xlsx
* Ensure the column header is exactly: 'Numbers'

## ▶️ Run Script

`python main.py`

## ⚙️ How It Works

* Loads environment variables
* Reads the message file
* Loads numbers using pandas
* Sends each message via pywhatkit.sendwhatmsg_instantly()
* Waits 5 seconds each loop to avoid blocking

## 🧠 Important Notes

* WhatsApp Web must be logged in on your default browser
* Keep your internet connection stable
* Do not close browser while sending
* Use ethically — mass spam is against WhatsApp Terms

