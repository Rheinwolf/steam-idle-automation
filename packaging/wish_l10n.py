"""Copies the texts about the wishlist from the desktop app into the tables of the phone apps (v3.3.3).

Run:  PYTHONPATH=src python packaging/wish_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

KEYS = {**{key: key for key in (
    "wp_sum", "wp_until", "wp_today", "wp_low_ever", "wp_low_seen", "wp_col_low", "wp_set", "wp_most", "wp_cut", "wp_at_low", "wp_mute", "wp_own_hint", "wp_clear",
    "wp_silent", "wp_show_all", "wp_show_sale", "wp_show_fits", "wp_show_own")},
        "wp_title": "wish_title", "wp_look": "wish_check_now", "wp_looking": "wish_loading", "wp_err_net": "wish_error", "wp_err_empty": "wish_empty", "wp_err_noid": "wish_no_steamid",
        "wp_checked": "gw_checked"}
ORDER = {"wp_sum": ("n", "sale", "fits"), "wp_low_seen": ("date", "price")}
PHONE = {      # the line at the end of the page, only on the phone
    "en": "The list comes from your PC over the encrypted line, and the phone keeps nothing of it. Nothing is ever bought.",
    "de": "Die Liste kommt von deinem PC, immer über die verschlüsselte Leitung. Das Handy speichert nichts davon. Gekauft wird nie etwas.",
    "fr": "La liste vient de ton PC par la liaison chiffrée, et le téléphone n'en garde rien. Rien n'est jamais acheté.",
    "es": "La lista llega de tu PC por la conexión cifrada y el teléfono no guarda nada de ella. Nunca se compra nada.",
    "it": "La lista arriva dal tuo PC tramite la connessione cifrata e il telefono non ne conserva nulla. Non viene mai acquistato nulla.",
    "pt-BR": "A lista vem do seu PC pela conexão criptografada, e o celular não guarda nada dela. Nada é comprado, nunca.",
    "nl": "De lijst komt van je pc via de versleutelde verbinding en de telefoon bewaart er niets van. Er wordt nooit iets gekocht.",
    "pl": "Lista pochodzi z twojego komputera przez szyfrowane połączenie, a telefon niczego z niej nie zapisuje. Nic nigdy nie jest kupowane.",
    "ru": "Список приходит с вашего ПК по зашифрованному каналу, телефон ничего из него не сохраняет. Ничего никогда не покупается.",
    "uk": "Список надходить з вашого ПК зашифрованим каналом, телефон нічого з нього не зберігає. Нічого ніколи не купується.",
    "tr": "Liste, şifreli bağlantı üzerinden bilgisayarından gelir ve telefon hiçbirini saklamaz. Hiçbir zaman bir şey satın alınmaz.",
    "ja": "リストは暗号化された接続でPCから届き、スマートフォンには何も保存されません。購入が行われることは決してありません。",
    "zh-CN": "列表通过加密连接来自你的电脑，手机不会保存其中任何内容。绝不会购买任何东西。",
    "zh-TW": "清單透過加密連線來自你的電腦，手機不會儲存其中任何內容。絕不會購買任何東西。",
    "ko": "목록은 암호화된 연결을 통해 PC에서 오며 휴대폰에는 아무것도 저장되지 않습니다. 구매는 절대 이루어지지 않습니다.",
    "ar": "تأتي القائمة من حاسوبك عبر الاتصال المشفّر، ولا يحتفظ الهاتف بأي شيء منها. لا يُشترى أي شيء أبدًا.",
    "hi": "सूची आपके PC से एन्क्रिप्टेड कनेक्शन के ज़रिए आती है और फ़ोन उसका कुछ भी सहेजता नहीं। कभी कुछ भी ख़रीदा नहीं जाता।",
}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    if path.stem not in PHONE:        # languages after v3.6.2 have their texts in the .tsv file only
        continue
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in (*KEYS, "wp_phone")]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    lines.append("wp_phone\t" + PHONE[path.stem])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
