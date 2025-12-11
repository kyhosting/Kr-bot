from pyrogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from config import is_owner, REQUIRED_GROUPS


def get_main_keyboard(user_id: int, is_private: bool = True) -> ReplyKeyboardMarkup:
    if is_owner(user_id):
        keyboard = [
            [KeyboardButton("🜲 Menu Utama 🜲")],
            [KeyboardButton("🜲 Owner Panel 🜲")]
        ]
    else:
        if is_private:
            keyboard = [
                [KeyboardButton("🜲 Menu Utama 🜲")],
                [KeyboardButton("🜲 VIP 🜲"), KeyboardButton("🜲 VVIP 🜲")],
                [KeyboardButton("🎁 Redeem Code"), KeyboardButton("🜲 Profil 🜲")]
            ]
        else:
            keyboard = [
                [KeyboardButton("🜲 Menu Utama 🜲")],
                [KeyboardButton("🜲 VIP 🜲"), KeyboardButton("🜲 VVIP 🜲")],
                [KeyboardButton("🎁 Redeem Code")]
            ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_menu_keyboard(user_id: int) -> ReplyKeyboardMarkup:
    if is_owner(user_id):
        keyboard = [
            [KeyboardButton("🜲 MSG TO TXT 🜲"), KeyboardButton("🜲 TXT TO VCF 🜲")],
            [KeyboardButton("🜲 VCF TO TXT 🜲"), KeyboardButton("🜲 XLS TO VCF 🜲")],
            [KeyboardButton("🜲 RAPIKAN TXT 🜲"), KeyboardButton("🜲 GABUNG FILE 🜲")],
            [KeyboardButton("🜲 HITUNG KONTAK 🜲"), KeyboardButton("🜲 CEK NAMA 🜲")],
            [KeyboardButton("🜲 SPLIT FILE 🜲"), KeyboardButton("🜲 CREATE ADM/NAVY 🜲")],
            [KeyboardButton("🜲 STATUS 🜲")],
            [KeyboardButton("🔙 KEMBALI 🔙")]
        ]
    else:
        keyboard = [
            [KeyboardButton("🜲 MSG TO TXT 🜲"), KeyboardButton("🜲 TXT TO VCF 🜲")],
            [KeyboardButton("🜲 VCF TO TXT 🜲"), KeyboardButton("🜲 XLS TO VCF 🜲")],
            [KeyboardButton("🜲 RAPIKAN TXT 🜲"), KeyboardButton("🜲 GABUNG FILE 🜲")],
            [KeyboardButton("🜲 HITUNG KONTAK 🜲"), KeyboardButton("🜲 CEK NAMA 🜲")],
            [KeyboardButton("🜲 SPLIT FILE 🜲"), KeyboardButton("🜲 CREATE ADM/NAVY 🜲")],
            [KeyboardButton("🜲 STATUS 🜲"), KeyboardButton("🎁 Redeem Code")],
            [KeyboardButton("🔙 KEMBALI 🔙")]
        ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_cancel_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [[KeyboardButton("❌ BATAL ❌")]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_done_batal_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("✅ Done"), KeyboardButton("❌ Batal")],
        [KeyboardButton("⏭️ Lanjut")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_mode_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🜲 MODE A - GUIDED 🜲")],
        [KeyboardButton("🜲 MODE B - AUTO PARSE 🜲")],
        [KeyboardButton("🜲 MODE C - MINIMAL 🜲")],
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_split_mode_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🜲 PER KONTAK 🜲"), KeyboardButton("🜲 PER BAGIAN 🜲")],
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_merge_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("✅ SELESAI ✅")],
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_verification_keyboard() -> InlineKeyboardMarkup:
    buttons = []
    
    if len(REQUIRED_GROUPS) >= 1 and REQUIRED_GROUPS[0].get("link"):
        buttons.append([InlineKeyboardButton("🜲 Join Grup 1 🜲", url=REQUIRED_GROUPS[0]["link"])])
    
    if len(REQUIRED_GROUPS) >= 2 and REQUIRED_GROUPS[1].get("link"):
        buttons.append([InlineKeyboardButton("🜲 Join Grup 2 🜲", url=REQUIRED_GROUPS[1]["link"])])
    
    buttons.append([InlineKeyboardButton("🜲 Verifikasi Ulang 🜲", callback_data="verify_recheck")])
    
    return InlineKeyboardMarkup(buttons)


def get_owner_panel_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🜲 Statistik 🜲"), KeyboardButton("🜲 Lihat Users 🜲")],
        [KeyboardButton("🜲 Tambah VIP 🜲"), KeyboardButton("🜲 Tambah VVIP 🜲")],
        [KeyboardButton("🜲 Buat Redeem 🜲"), KeyboardButton("🜲 Lihat Redeem 🜲")],
        [KeyboardButton("🜲 Ban User 🜲"), KeyboardButton("🜲 Unban User 🜲")],
        [KeyboardButton("📢 Broadcast")],
        [KeyboardButton("🔙 KEMBALI 🔙")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_redeem_type_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🎲 RANDOM CODE")],
        [KeyboardButton("✍️ CUSTOM CODE")],
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_role_duration_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🜲 1 Hari 🜲"), KeyboardButton("🜲 7 Hari 🜲")],
        [KeyboardButton("🜲 30 Hari 🜲"), KeyboardButton("🜲 90 Hari 🜲")],
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_confirm_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("✅ KONFIRMASI"), KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_broadcast_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("❌ BATAL ❌")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_limit_upgrade_inline() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton("🎁 Gunakan Redeem Code", callback_data="use_redeem")],
        [InlineKeyboardButton("💎 Upgrade ke VVIP", callback_data="upgrade_vvip")],
        [InlineKeyboardButton("📞 Hubungi Admin", url="https://t.me/KIFZLDEV")]
    ]
    return InlineKeyboardMarkup(buttons)
