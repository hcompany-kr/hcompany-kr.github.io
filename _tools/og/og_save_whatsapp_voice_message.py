"""왓츠앱 음성 메시지 저장 글(ref save-whatsapp-voice-message) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_save_whatsapp_voice_message.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 왓츠앱', '왓츠앱 음성 메시지 저장하는 법', '안드로이드 저장 위치와 보관 방법', '왓츠앱 도움말 기준 · TalkSafe',
        [('폴더', 'WhatsApp Voice Notes', '숨김 폴더'), ('나에게 전달', '내 이름 채팅', '왓츠앱 안에'),
         ('내보내기·백업', 'Export chat · Chat backup', '휴대폰을 바꿀 때'), ('TalkSafe', '음성 메시지로 안 오는 말', '왓츠앱으로 공유')]),
 'en': ('HOW-TO · WHATSAPP', 'How to save a WhatsApp voice message on Android', 'Where it is stored and how to keep it', 'From WhatsApp Help · TalkSafe',
        [('Folder', 'WhatsApp Voice Notes', 'hidden folder'), ('Forward', 'chat with yourself', 'in WhatsApp'),
         ('Export, backup', 'Export chat · Chat backup', 'new phone'), ('TalkSafe', 'words said out loud', 'to WhatsApp')]),
 'ja': ('使い方 · WhatsApp', 'WhatsAppの<br>ボイスメッセージを<br>保存する方法', 'Androidの保存先と残し方', 'WhatsAppヘルプより · TalkSafe',
        [('フォルダ', 'WhatsApp Voice Notes', '隠しフォルダ'), ('自分に転送', '自分とのチャット', 'WhatsAppの中に'),
         ('エクスポート', 'Export chat · Chat backup', '機種変更のとき'), ('TalkSafe', '口頭で交わした言葉', 'WhatsAppへ共有')]),
 'es': ('GUÍA · WHATSAPP', 'Cómo guardar un audio de WhatsApp en Android', 'Dónde se guarda y cómo conservarlo', 'Según la ayuda de WhatsApp · TalkSafe',
        [('Carpeta', 'WhatsApp Voice Notes', 'carpeta oculta'), ('Reenviar', 'chat contigo mismo', 'en WhatsApp'),
         ('Exportar, copia', 'Exportar chat · Copia', 'móvil nuevo'), ('TalkSafe', 'lo dicho en voz alta', 'a WhatsApp')]),
 'it': ('GUIDA · WHATSAPP', 'Come salvare un vocale WhatsApp su Android', 'Dove viene salvato e come conservarlo', 'Dalla guida WhatsApp · TalkSafe',
        [('Cartella', 'WhatsApp Voice Notes', 'cartella nascosta'), ('Inoltra', 'chat con te stesso', 'in WhatsApp'),
         ('Esporta, backup', 'Esporta chat · Backup', 'nuovo telefono'), ('TalkSafe', 'parole dette a voce', 'su WhatsApp')]),
 'de': ('ANLEITUNG · WHATSAPP', 'WhatsApp-Sprachnachricht auf Android speichern', 'Wo sie liegt und wie Sie sie behalten', 'Laut WhatsApp-Hilfe · TalkSafe',
        [('Ordner', 'WhatsApp Voice Notes', 'versteckt'), ('Weiterleiten', 'Chat mit sich selbst', 'in WhatsApp'),
         ('Export, Backup', 'Chat exportieren · Backup', 'neues Handy'), ('TalkSafe', 'laut Gesagtes', 'an WhatsApp')]),
 'fr': ('GUIDE · WHATSAPP', 'Enregistrer un message vocal WhatsApp sur Android', 'Où il est stocké et comment le garder', 'D’après l’aide WhatsApp · TalkSafe',
        [('Dossier', 'WhatsApp Voice Notes', 'dossier masqué'), ('Transférer', 'discussion avec soi', 'dans WhatsApp'),
         ('Export, sauvegarde', 'Exporter · Sauvegarde', 'nouveau téléphone'), ('TalkSafe', 'les mots dits à voix haute', 'vers WhatsApp')]),
 'tr': ('REHBER · WHATSAPP', 'WhatsApp sesli mesajı Android’de nasıl kaydedilir?', 'Nerede durur, nasıl saklanır', 'WhatsApp yardımına göre · TalkSafe',
        [('Klasör', 'WhatsApp Voice Notes', 'gizli klasör'), ('İlet', 'kendinizle sohbet', 'WhatsApp içinde'),
         ('Dışa aktar, yedek', 'Sohbeti dışa aktar · Yedek', 'yeni telefon'), ('TalkSafe', 'yüz yüze söylenenler', 'WhatsApp’a')]),
 'pt-br': ('GUIA · WHATSAPP', 'Como salvar áudio do WhatsApp no Android', 'Onde ele fica e como guardar', 'Segundo a ajuda do WhatsApp · TalkSafe',
        [('Pasta', 'WhatsApp Voice Notes', 'pasta oculta'), ('Encaminhar', 'conversa com você', 'no WhatsApp'),
         ('Exportar, backup', 'Exportar conversa · Backup', 'celular novo'), ('TalkSafe', 'o que é dito em voz alta', 'para o WhatsApp')]),
 'pl': ('PORADNIK · WHATSAPP', 'Jak zapisać wiadomość głosową z WhatsAppa', 'Gdzie jest na Androidzie i jak ją zachować', 'Wg pomocy WhatsAppa · TalkSafe',
        [('Folder', 'WhatsApp Voice Notes', 'ukryty folder'), ('Przekaż', 'czat z samym sobą', 'w WhatsAppie'),
         ('Eksport, kopia', 'Eksportuj czat · Kopia', 'nowy telefon'), ('TalkSafe', 'słowa mówione na głos', 'do WhatsAppa')]),
 'nl': ('HANDLEIDING · WHATSAPP', 'Een WhatsApp-spraakbericht opslaan op Android', 'Waar het staat en hoe je het bewaart', 'Volgens WhatsApp-hulp · TalkSafe',
        [('Map', 'WhatsApp Voice Notes', 'verborgen map'), ('Doorsturen', 'chat met jezelf', 'in WhatsApp'),
         ('Export, back-up', 'Chat exporteren · Back-up', 'nieuwe telefoon'), ('TalkSafe', 'wat hardop gezegd wordt', 'naar WhatsApp')]),
 'cs': ('NÁVOD · WHATSAPP', 'Jak uložit hlasovou zprávu z WhatsAppu', 'Kde je na Androidu a jak ji zachovat', 'Podle nápovědy WhatsAppu · TalkSafe',
        [('Složka', 'WhatsApp Voice Notes', 'skrytá složka'), ('Přeposlat', 'chat se sebou', 've WhatsAppu'),
         ('Export, záloha', 'Exportovat chat · Záloha', 'nový telefon'), ('TalkSafe', 'slova řečená nahlas', 'do WhatsAppu')]),
 'hi': ('गाइड · WhatsApp', 'Android पर WhatsApp वॉइस मैसेज कैसे सेव करें', 'कहाँ सेव होता है और कैसे रखें', 'WhatsApp हेल्प के अनुसार · TalkSafe',
        [('फ़ोल्डर', 'WhatsApp Voice Notes', 'छिपा फ़ोल्डर'), ('फ़ॉरवर्ड', 'अपनी चैट', 'WhatsApp में'),
         ('एक्सपोर्ट, बैकअप', 'चैट एक्सपोर्ट · बैकअप', 'नया फ़ोन'), ('TalkSafe', 'बोलकर कही गई बात', 'WhatsApp पर')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('save-whatsapp-voice-message', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
