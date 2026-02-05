# Minicom 2.0

A simple chat support system where customers can talk to admins — and when no admin is available, an AI assistant steps in to help.

---

## What's New in 2.0

### 1. AI Support When Admins Are Away
When no admin is online, customers aren't left waiting. An AI assistant automatically greets them and helps identify their issue. The AI will:
- Ask what problem they're having
- Ask a few follow-up questions to understand the issue
- Create a summary and send it to the admin for later

### 2. Live Status Indicator
The customer chat now shows a colored dot next to "Chat with Support":
- **Green dot** = An admin is online and ready to help
- **Grey dot** = No admin available (AI will assist instead)

### 3. Escalated Issues Panel
Admins now see an "Escalated Issues" section on their dashboard. When the AI finishes helping a customer, it creates a summary card showing:
- Who the customer is
- What their issue is about
- A quick summary of the conversation
- When it happened

### 4. Visual Improvements
- Modern dark theme throughout
- Animated background with floating dots
- Smooth transitions and hover effects
- Clean, readable chat bubbles with timestamps

---

## How to Run the Project

### Step 0: Add Your OpenAI API Key

The AI assistant needs an OpenAI API key to work. You have two options:

**Option A: Set it in the settings file**
1. Open `django/minicom/settings.py`
2. Find the line at the bottom that says `OPENAI_API_KEY = ...`
3. Add your key between the quotes: `OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', 'your-key-here')`

**Option B: Set it as an environment variable**
Before starting the Django server, run:
```bash
export OPENAI_API_KEY=your-key-here
```

You can get an API key from https://platform.openai.com/api-keys

---

### Step 1: Start the Django Server (Backend)

Open your terminal and run these commands:

```bash
cd django
source venv/bin/activate
python manage.py runserver 3001
```

You should see something like:
```
Starting development server at http://127.0.0.1:3001/
```

Keep this terminal window open.

---

### Step 2: Start the Customer Website

Open a **new terminal window** and run:

```bash
cd customer-website
python -m http.server 8010
```

You should see:
```
Serving HTTP on :: port 8010 ...
```

Keep this terminal window open too.

---

### Step 3: Start the Admin Website

Open another **new terminal window** and run:

```bash
cd admin-website
python -m http.server 8011
```

You should see:
```
Serving HTTP on :: port 8011 ...
```

---

### Step 4: Open in Your Browser

- **Customer page**: Go to http://localhost:8010
- **Admin page**: Go to http://localhost:8011

---

## How to Test the AI Feature

1. Open the **customer page** (http://localhost:8010)
2. Enter any email and click "Sign Up"
3. Notice the **grey dot** next to "Chat with Support" — this means no admin is online
4. You'll see a message from the AI: "🤖 No admins are currently available..."
5. Type a message describing an issue (e.g., "I can't log into my account")
6. The AI will respond and ask questions
7. After the conversation, the AI will escalate the issue

Now open the **admin page** (http://localhost:8011):
- You'll see the escalated issue in the "Escalated Issues" section
- Click on the user in "All Users" to see the full conversation history

---

## How Normal Admin Chat Works

1. Open the **admin page** first and click on a user
2. The customer's **dot turns green** — admin is now online
3. Any messages the customer sends go directly to the admin
4. The AI stays quiet when an admin is available

---

## Quick Summary

| What | Where |
|------|-------|
| Customer chat | http://localhost:8010 |
| Admin dashboard | http://localhost:8011 |
| Django backend | Runs on port 3001 |

That's it! Three terminal windows, three commands, and you're ready to go.
