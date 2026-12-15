🌐 **English** · [فارسی](README.fa.md)

# TabchiCreator Telegram Bot

A Telegram bot built with **Telethon** and **MongoDB** for creating, selling, and managing Telegram **Tabchi** (automated advertising userbot) accounts with subscription uptime tracking and an admin management panel.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-MTProto-26A5E4?logo=telegram&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-pymongo-47A248?logo=mongodb&logoColor=white)

## Features

- **Tabchi Account Creation & Login**
  - Supports **Pro** (`تبچی پرو`) and **Normal** (`تبچی معمولی`) tiers.
  - Interactive phone number, verification code, and 2FA password login flow.
  - Stores isolated Telethon `.session` files under `./sessions/` with randomized device metadata (`modules/resiver/device.py`).
- **Tabchi Management Panel**
  - Send or forward messages to all dialogs, private chats (PVs), groups, or active group members.
  - Group-to-group operations and adding PV contacts to groups.
  - Join/leave groups, clear account dialogs, and view live account info & remaining uptime.
  - Edit account profile (first name, last name, bio, username, and profile photo).
- **Subscription & Uptime Tracking**
  - Minute-by-minute cron job (`aiocron`) deducts active Tabchi uptime.
  - Automatically notifies owners at `24h`, `12h`, `6h`, `3h`, and upon subscription expiration.
  - Supports 30, 60, and 90-day subscription extensions.
- **Forced Channel Join**
  - Verifies user membership in configured Telegram channels before allowing access.
- **Admin Panel (`/panel`)**
  - View bot statistics.
  - Manage admins (add, remove, list).
  - Manage forced-join channels (add, remove, list).
  - Manage user balances (add/deduct coins individually or globally) and inspect user profiles.
  - Broadcast or forward messages to all users.

## Tech Stack

- **Language:** Python 3.11+ (`StrEnum`, `match/case`, union type syntax)
- **Telegram Client:** [Telethon](https://docs.telethon.dev/)
- **Database:** [MongoDB](https://www.mongodb.com/) via `pymongo`
- **Scheduler:** `aiocron`
- **Validation / Models:** `pydantic`
- **Persian Calendar:** `jdatetime`

## Project Structure

```text
TabchiCreator-TelegramBot/
├── config/
│   ├── __init__.py
│   ├── config.py              # Bot credentials (BotConfig)
│   └── strings.py
├── modules/
│   ├── app.py                 # Telethon TelegramClient initialization
│   ├── buttons/               # Text, inline, and URL keyboard builders
│   ├── database/
│   │   └── database.py        # MongoDB client, collections & Database helpers
│   ├── enums/
│   │   └── enums.py           # Tabchi types, plans, uptime & send/forward enums
│   ├── errors/
│   │   └── resiver.py         # Custom login/session exceptions
│   ├── handlers/              # Message, inline callback, step & rule handlers
│   ├── models/
│   │   └── step.py            # Pydantic state models
│   ├── payment/
│   │   └── routers.py
│   ├── resiver/
│   │   ├── device.py          # Device & API ID/hash presets
│   │   └── login.py           # Telethon userbot login & session generator
│   ├── source/
│   │   └── tabchi_pro_manual/
│   │       └── tabchi.py      # Tabchi userbot actions & dialog/profile controls
│   └── tools/
│       ├── cron_jobs.py       # Uptime deduction & expiry notifications
│       ├── forced_join.py     # Channel membership verification
│       ├── loger.py           # File logger configuration
│       ├── regexs.py          # Phone number regex helpers
│       ├── second_to_time.py
│       └── sender.py          # Bulk broadcast/forward helper
└── main.py                    # Bot entry point & handler registration
```

## Getting Started

### Prerequisites

- Python **3.11** or higher
- A running **MongoDB** instance (`mongodb://localhost:27017`)
- Telegram API credentials (`api_id`, `api_hash`) from [my.telegram.org](https://my.telegram.org) and a bot token from [@BotFather](https://t.me/BotFather)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Arbabpouri/TabchiCreator-TelegramBot.git
   cd TabchiCreator-TelegramBot
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required packages:
   ```bash
   pip install telethon pymongo aiocron pydantic jdatetime
   ```

## Configuration

Update `config/config.py` with your Telegram bot credentials:

| Key | Description |
| --- | --- |
| `session_name` | Telethon session file name for the main bot (default: `"bot"`) |
| `api_id` | Your Telegram API ID |
| `api_hash` | Your Telegram API Hash |
| `bot_token` | Your Telegram Bot Token from `@BotFather` |
| `bot_username` | Your bot's username without `@` |

> **Note:** MongoDB connection (`mongodb://localhost:27017`, database `dbtc`), default admin IDs, and default Tabchi pricing are configured in `modules/database/database.py`.

## Usage

Make sure MongoDB is running, then start the bot:

```bash
python main.py
```

### Bot Commands

- `/start` — Register user and open the main menu (create Tabchi, account info, my bots, shop, help, rules, support)
- `/panel` — Open the admin management panel (accessible to admins registered in MongoDB)
