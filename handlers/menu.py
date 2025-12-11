from pyrogram import Client, filters
from pyrogram.types import Message

from config import is_owner, VIP_BENEFITS, VVIP_BENEFITS, VIP_PRICES, VVIP_PRICES
from core.error_handler import handle_errors
from utils.keyboards import get_menu_keyboard, get_main_keyboard
from utils.messages import Messages


@handle_errors
async def show_menu(client: Client, message: Message):
    user_id = message.from_user.id
    keyboard = get_menu_keyboard(user_id)
    text = Messages.get_menu_message()

    await message.reply_text(
        text,
        reply_markup=keyboard
    )


@handle_errors
async def show_status(client: Client, message: Message):
    from core.database import db
    from handlers.start import format_remaining_time, get_user_display_name

    user = message.from_user
    user_id = user.id

    db_user = await db.get_user(user_id)

    if is_owner(user_id):
        role = "OWNER"
        limit_remaining = "∞"
        expired_at = "—"
    elif db_user:
        role = db_user.get("role", "reguler").upper()
        daily_limit = db_user.get("daily_limit", 10)
        daily_used = db_user.get("daily_used", 0)
        limit_remaining = max(0, daily_limit - daily_used)
        expired_at = format_remaining_time(db_user.get("expired_at"))
    else:
        role = "REGULER"
        limit_remaining = 10
        expired_at = "—"

    total_ops = db_user.get("operation_count", 0) if db_user else 0

    status_text = f"""```
📊 STATUS AKUN
───────────────────────────────────────
• NAMA          : {get_user_display_name(user)}
• ID            : {user_id}
• ROLE          : {role}
• MASA AKTIF    : {expired_at}
• LIMIT HARIAN  : {limit_remaining}
• TOTAL OPERASI : {total_ops}
───────────────────────────────────────
```"""

    await message.reply_text(status_text)


@handle_errors
async def show_vip_info(client: Client, message: Message):
    user_id = message.from_user.id
    
    benefits_list = "\n".join([f"• {b}" for b in VIP_BENEFITS])
    
    text = f"""```
⭐ VIP MEMBERSHIP
───────────────────────────────────────

📌 Keuntungan VIP:
{benefits_list}

───────────────────────────────────────
💰 HARGA PAKET VIP
───────────────────────────────────────
• 1 Hari  : Rp {VIP_PRICES['1_day']:,}
• 7 Hari  : Rp {VIP_PRICES['7_days']:,}
• 30 Hari : Rp {VIP_PRICES['30_days']:,}

───────────────────────────────────────
📞 Hubungi @KIFZLDEV untuk upgrade
───────────────────────────────────────
```"""

    await message.reply_text(text, reply_markup=get_main_keyboard(user_id))


@handle_errors
async def show_vvip_info(client: Client, message: Message):
    user_id = message.from_user.id
    
    benefits_list = "\n".join([f"• {b}" for b in VVIP_BENEFITS])
    
    text = f"""```
💎 VVIP MEMBERSHIP
───────────────────────────────────────

📌 Keuntungan VVIP:
{benefits_list}

───────────────────────────────────────
💰 HARGA PAKET VVIP
───────────────────────────────────────
• 1 Hari  : Rp {VVIP_PRICES['1_day']:,}
• 7 Hari  : Rp {VVIP_PRICES['7_days']:,}
• 30 Hari : Rp {VVIP_PRICES['30_days']:,}

───────────────────────────────────────
📞 Hubungi @KIFZLDEV untuk upgrade
───────────────────────────────────────
```"""

    await message.reply_text(text, reply_markup=get_main_keyboard(user_id))


@handle_errors
async def show_profile(client: Client, message: Message):
    from core.database import db
    from handlers.start import format_remaining_time, get_user_display_name
    
    user = message.from_user
    user_id = user.id
    
    db_user = await db.get_user(user_id)
    
    if is_owner(user_id):
        role = "OWNER"
        limit_remaining = "∞"
        expired_at = "Unlimited"
        daily_limit = "∞"
        status = "Active"
    elif db_user:
        role = db_user.get("role", "reguler").upper()
        daily_limit = db_user.get("daily_limit", 10)
        daily_used = db_user.get("daily_used", 0)
        limit_remaining = max(0, daily_limit - daily_used)
        expired_at = format_remaining_time(db_user.get("expired_at"))
        status = db_user.get("status", "active").title()
    else:
        role = "REGULER"
        daily_limit = 10
        limit_remaining = 10
        expired_at = "—"
        status = "Active"
    
    total_ops = db_user.get("operation_count", 0) if db_user else 0
    joined_at = db_user.get("joined_at", "—") if db_user else "—"
    
    text = f"""```
👤 PROFIL PENGGUNA
───────────────────────────────────────

📋 INFORMASI AKUN
───────────────────────────────────────
• Nama      : {get_user_display_name(user)}
• Username  : @{user.username or '—'}
• ID        : {user_id}
• Status    : {status}

───────────────────────────────────────
⭐ MEMBERSHIP
───────────────────────────────────────
• Role         : {role}
• Masa Aktif   : {expired_at}
• Limit Harian : {daily_limit}
• Sisa Limit   : {limit_remaining}

───────────────────────────────────────
📊 STATISTIK
───────────────────────────────────────
• Total Operasi : {total_ops}
• Bergabung     : {joined_at}

───────────────────────────────────────
```"""

    await message.reply_text(text, reply_markup=get_main_keyboard(user_id))


def register_menu_handlers(app: Client):
    app.on_message(filters.regex("^🜲 Menu Utama 🜲$") & filters.private)(show_menu)
    app.on_message(filters.regex("^🜲 STATUS 🜲$") & filters.private)(show_status)
    app.on_message(filters.regex("^🜲 VIP 🜲$") & filters.private)(show_vip_info)
    app.on_message(filters.regex("^🜲 VVIP 🜲$") & filters.private)(show_vvip_info)
    app.on_message(filters.regex("^🜲 Profil 🜲$") & filters.private)(show_profile)
