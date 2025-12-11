# KIFZL DEV BOT - Pyrogram v2

## Overview

Bot Telegram premium berbasis Pyrogram v2 dengan SQLite database lokal. Bot ini adalah clone dari bot lama dengan enhanced infrastructure menggunakan Pyrogram async framework.

## Project Structure

```
/
├── bot.py                      # Main entry point
├── config.py                   # Configuration
├── requirements.txt            # Python dependencies
├── db/                         # SQLite database directory
│   └── data.db                 # SQLite database file
├── core/                       # Core modules
│   ├── database.py             # SQLite connection & models
│   ├── security.py             # AES-256 encryption
│   ├── logger.py               # Logging system with rotation
│   ├── error_handler.py        # Error handling
│   ├── limit_manager.py        # Daily limit management
│   └── background_tasks.py     # Auto tasks (expired check, cleanup)
├── handlers/                   # Command handlers
│   ├── start.py                # /start command
│   ├── menu.py                 # Menu system
│   ├── verify.py               # Group verification
│   ├── owner.py                # Owner panel
│   ├── redeem.py               # Redeem system
│   └── file_commands/          # File processing features
│       ├── buat_admin_navy.py  # 3 Mode (A, B, C)
│       ├── split_file.py       # 6 Steps
│       ├── gabung_file.py      # Auto detection TXT/VCF
│       ├── msg_to_txt.py       # Converter
│       ├── txt_to_vcf.py       # Converter
│       ├── vcf_to_txt.py       # Converter
│       ├── xlsx_to_vcf.py      # Converter
│       ├── rapikan_txt.py      # Text cleaning
│       ├── hitung_kontak.py    # Count contacts
│       └── cek_nama_kontak.py  # Check names
├── utils/                      # Utilities
│   ├── keyboards.py            # Reply keyboard layouts
│   ├── messages.py             # Template messages
│   ├── file_utils.py           # File processing utilities
│   ├── vcf_utils.py            # VCF processing
│   └── session_manager.py      # Session management
├── tmp/                        # Temporary files (auto delete)
└── logs/                       # Log files with rotation
```

## Features

### Role System
- **REGULER**: Limited access (10 daily operations)
- **VIP**: Full access (50 daily operations)
- **VVIP**: Premium access (100 daily operations)
- **OWNER**: Unlimited access + management

### Menu Buttons
1. **Menu Utama** - Main menu with all file tools
2. **STATUS** - View account status
3. **VIP** - VIP membership info
4. **VVIP** - VVIP membership info
5. **Profil** - Detailed user profile
6. **Redeem** - Redeem VIP/VVIP codes
7. **Owner Panel** - User management (owner only)
8. **KEMBALI** - Back to start

### File Processing Tools
1. **MSG → TXT**: Convert messages to text file
2. **TXT → VCF**: Convert text to VCF contacts
3. **VCF → TXT**: Extract numbers from VCF
4. **XLS → VCF**: Convert Excel to VCF
5. **RAPIKAN TXT**: Clean and format text files
6. **GABUNG FILE**: Merge multiple files
7. **SPLIT FILE**: Split files (6-step process)
8. **HITUNG KONTAK**: Count contacts
9. **CEK NAMA**: Check contact names
10. **CREATE ADMIN/NAVY**: Create admin & navy contacts (3 modes)

### Owner Panel Features
- View bot statistics
- View all users list
- Add VIP/VVIP to users
- Create redeem codes
- View active redeem codes
- Ban/Unban users
- Broadcast message to all users

### Systems
- **Redeem System**: VIP/VVIP code redemption
- **Owner Panel**: User management, statistics, code generation
- **Group Verification**: Required group membership
- **Background Tasks**: Auto expiry check, temp cleanup, session cleanup

## Environment Variables

Required:
- `TELEGRAM_BOT_TOKEN`: Bot token from @BotFather
- `API_ID`: Telegram API ID from my.telegram.org
- `API_HASH`: Telegram API Hash from my.telegram.org

Optional:
- `OWNER_ID`: Owner's Telegram user ID (default: 8317563450)
- `ENCRYPTION_KEY`: Key for AES-256 encryption

## Tech Stack
- Python 3.11+
- Pyrogram v2 (async Telegram MTProto)
- SQLite + aiosqlite (local database)
- cryptography (AES-256-GCM encryption)
- openpyxl (Excel processing)
- vobject (VCF processing)

## Running the Bot

```bash
python bot.py
```

## Recent Changes (December 2025)

### Feature Removal (December 11, 2025)
Removed the following features:
- **Monitoring Bot**: System metrics, alerts, response times, error rates
- **Manajemen Grup**: Group management features
- **Pengaturan Grup**: Group settings (required groups, welcome message, anti-spam, moderation)
- **Maintenance System**: Cache clearing, session reset, DB optimize, log cleaning
- **Sistem Bot**: Bot tokens, webhooks, auto restart, logging, security, performance settings
- **Bot Checker**: Check bot by token/username feature
- **Dashboard**: Real-time stats, user analytics, limit usage, bot fleet, export reports, alerts center

Consolidated broadcast feature - now only available in Owner Panel.

### Cleaned Files
- `core/monitoring.py` - Deleted
- `core/bot_checker.py` - Deleted
- `handlers/menu.py` - Simplified to only essential menu handlers
- `handlers/owner.py` - Simplified to core owner functions with single broadcast
- `utils/keyboards.py` - Removed unused keyboards
- `bot.py` - Removed monitoring imports and initialization
- `core/background_tasks.py` - Removed health check (monitoring dependency)

## User Preferences
- All interactions via keyboard buttons
- Markdown formatting for messages
- Auto-cleanup temporary files
- Session tracking for multi-step processes

## Anti-Theft Protection
Bot creator credit: @KIFZLDEV (must not be changed)

## Credits
Created by: @KIFZLDEV
