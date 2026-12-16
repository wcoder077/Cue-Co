# Prompter

A Telegram bot that turns a simple request into a clear, ready-to-copy prompt for another AI.

**Live demo:** TODO: add the bot link

**Screenshot:** TODO: add a screenshot of a chat with the bot

## The problem it solves

Short requests often give weak AI answers, because important details are missing. Prompter does not do the task itself. It finds the missing details and writes a full prompt that you can paste into ChatGPT, Claude, Gemini or another AI.

The bot interface is in Uzbek.

## Features

- **Three steps:** choose the target AI, send the task, choose the mode.
- **Target AIs:** ChatGPT, Claude, Gemini, DeepSeek, Microsoft Copilot, Perplexity, NotebookLM or another one.
- **Two modes:** the bot makes its own assumptions, or it asks up to 5 questions first. The questions can be skipped.
- **Materials:** add images, PDFs, text and code files, forwarded messages or text samples (up to 10 per prompt, 10 MB per file).
- **After the result:** get another version, or change the prompt for a different AI.
- **Model fallback:** if one Gemini model fails, the bot tries the next one.
- **Feedback:** `/taklif` sends a message to a Telegram group, and a reply in the group goes back to the user.

## Tech stack

- Python 3.11+
- aiogram 3
- Google Gemini API (`google-genai`)
- SQLite (feedback messages)
- `unittest`

## How to run

You need a bot token from [@BotFather](https://t.me/BotFather) and a Gemini API key.

```bash
git clone https://github.com/wcoder077/Cue-Co.git
cd Cue-Co
python -m venv .venv
source .venv/bin/activate      # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env           # Windows: Copy-Item .env.example .env
```

Write your own values in `.env`, then start the bot:

```bash
python bot.py
```

Run the tests (they use fake AI answers, so no keys are needed):

```bash
python -m unittest discover -s tests -v
```

A longer guide in Uzbek is in [RUN.md](RUN.md).

## Environment variables

| Name | Required | What it is |
| --- | --- | --- |
| `TELEGRAM_BOT_TOKEN` | Yes | Bot token from BotFather |
| `GEMINI_API_KEY` | Yes | Google Gemini API key |
| `GEMINI_MODELS` | No | Models to try in order, separated by commas |
| `FEEDBACK_CHAT_ID` | For `/taklif` | ID of the group that receives feedback. Set your own group here |

## Commands

| Command | What it does |
| --- | --- |
| `/start` | Start the bot |
| `/new` | Create a new prompt |
| `/materials` | Show or clear materials |
| `/reference` | Add a text sample |
| `/cancel` | Cancel the current process |
| `/taklif` | Send a suggestion or complaint |
| `/help` | Show the guide |
| `/commands` | Show all commands |

## Project structure

```text
bot.py         Starts the bot
feedback.py    The /taklif feature
ai/            Gemini client with model fallback
architect/     Prompt logic: understand, decide, ask, build, review
bot/           Telegram handlers, keyboards, messages, states, materials
utils/         Small helper code
tests/         Tests with fake AI answers
```

## Status and roadmap

The main flow is complete.

- [ ] Keep the user's progress after a restart (it is stored in memory now)
- [ ] Add a screenshot and a bot link
