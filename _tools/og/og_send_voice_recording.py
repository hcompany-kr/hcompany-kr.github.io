"""긴 녹음 파일 보내는 법 글(ref send-voice-recording) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_send_voice_recording.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS

C = {
 'ko': ('사용법 · 보내기', '긴 녹음 파일, 메신저·메일로 안 보내질 때', '보내는 방법마다 크기 한도가 다릅니다.', '보내기 · TalkSafe',
        [('왓츠앱', '문서로 보내기', '2GB까지'), ('개인 Gmail', '첨부 25MB까지', '넘으면 드라이브 링크'),
         ('갤럭시 음성 녹음', '길게 누르기 >', '공유'), ('TalkSafe', '앱 안에서 공유', '필요한 부분만 잘라서')]),
 'en': ('HOW-TO · SHARING', 'How to send a long voice recording from Android', 'How you send it decides the limit.', 'Sharing · TalkSafe',
        [('WhatsApp', 'send as Document', 'up to 2 GB'), ('Personal Gmail', 'attachments to 25 MB', 'bigger: Drive link'),
         ('Galaxy Voice Recorder', 'tap and hold >', 'Share'), ('TalkSafe', 'share from the app', 'trim just the part')]),
 'ja': ('使い方 · 送信', '長い録音ファイル<br>送れないときは', '送り方でサイズの上限が決まります。', '送信 · TalkSafe',
        [('WhatsApp', '書類として送る', '2GBまで'), ('個人のGmail', '添付は25MBまで超えたら', 'ドライブのリンク'),
         ('Galaxyボイスレコーダー', '長押し >', '共有'), ('TalkSafe', 'アプリ内から共有', '必要な部分だけ切り取り')]),
 'es': ('GUÍA · ENVIAR', 'Cómo enviar una grabación de voz larga desde Android', 'La forma de enviarla decide el límite.', 'Enviar · TalkSafe',
        [('WhatsApp', 'como Documento', 'hasta 2 GB'), ('Gmail personal', 'adjuntos hasta 25 MB', 'más: enlace de Drive'),
         ('Grabadora Galaxy', 'mantener pulsado >', 'Compartir'), ('TalkSafe', 'compartir desde la app', 'recortar solo lo útil')]),
 'it': ('GUIDA · INVIO', 'Come inviare una registrazione vocale lunga da Android', 'Il modo di invio decide il limite.', 'Invio · TalkSafe',
        [('WhatsApp', 'come Documento', 'fino a 2 GB'), ('Gmail personale', 'allegati fino a 25 MB', 'oltre: link di Drive'),
         ('Registratore Galaxy', 'tieni premuto >', 'Condividi'), ('TalkSafe', 'condividi dall’app', 'ritaglia solo il pezzo')]),
 'de': ('ANLEITUNG · SENDEN', 'Lange Sprachaufnahme von Android senden', 'Der Versandweg bestimmt die Grenze.', 'Senden · TalkSafe',
        [('WhatsApp', 'als Dokument', 'bis 2 GB'), ('Privates Gmail', 'Anhänge bis 25 MB', 'größer: Drive-Link'),
         ('Galaxy-Sprachrekorder', 'gedrückt halten >', 'Teilen'), ('TalkSafe', 'aus der App teilen', 'nur den Teil schneiden')]),
 'fr': ('GUIDE · ENVOI', 'Envoyer un long enregistrement vocal depuis Android', 'Le mode d’envoi fixe la limite.', 'Envoi · TalkSafe',
        [('WhatsApp', 'en Document', 'jusqu’à 2 Go'), ('Gmail personnel', 'pièces jointes 25 Mo', 'au-delà : lien Drive'),
         ('Enregistreur Galaxy', 'appui prolongé >', 'Partager'), ('TalkSafe', 'partager depuis l’appli', 'découper l’extrait')]),
 'tr': ('REHBER · GÖNDERME', 'Android’den uzun ses kaydı nasıl gönderilir?', 'Gönderme yolu sınırı belirler.', 'Gönderme · TalkSafe',
        [('WhatsApp', 'Belge olarak', '2 GB’a kadar'), ('Kişisel Gmail', 'ekler 25 MB’a kadar', 'büyükse Drive bağlantısı'),
         ('Galaxy Ses Kaydedici', 'basılı tutun >', 'Paylaş'), ('TalkSafe', 'uygulamadan paylaşın', 'yalnızca gereken kısım')]),
 'pt-br': ('GUIA · ENVIAR', 'Como enviar uma gravação de voz longa pelo Android', 'O jeito de enviar define o limite.', 'Enviar · TalkSafe',
        [('WhatsApp', 'como Documento', 'até 2 GB'), ('Gmail pessoal', 'anexos até 25 MB', 'acima: link do Drive'),
         ('Gravador Galaxy', 'tocar e segurar >', 'Compartilhar'), ('TalkSafe', 'compartilhe pelo app', 'corte só o trecho')]),
 'pl': ('PORADNIK · WYSYŁANIE', 'Jak wysłać długie nagranie głosowe z Androida', 'Sposób wysyłki decyduje o limicie.', 'Wysyłanie · TalkSafe',
        [('WhatsApp', 'jako Dokument', 'do 2 GB'), ('Prywatny Gmail', 'załączniki do 25 MB', 'więcej: link do Dysku'),
         ('Dyktafon Galaxy', 'przytrzymaj >', 'Udostępnij'), ('TalkSafe', 'udostępnij z aplikacji', 'wytnij tylko fragment')]),
 'nl': ('HANDLEIDING · VERSTUREN', 'Een lange spraakopname versturen vanaf Android', 'De manier van versturen bepaalt de grens.', 'Versturen · TalkSafe',
        [('WhatsApp', 'als Document', 'tot 2 GB'), ('Persoonlijk Gmail', 'bijlagen tot 25 MB', 'groter: Drive-link'),
         ('Galaxy Spraakrecorder', 'ingedrukt houden >', 'Delen'), ('TalkSafe', 'delen vanuit de app', 'alleen het stuk knippen')]),
 'cs': ('NÁVOD · ODESLÁNÍ', 'Jak poslat dlouhou hlasovou nahrávku z Androidu', 'Limit určuje způsob odeslání.', 'Odeslání · TalkSafe',
        [('WhatsApp', 'jako Dokument', 'do 2 GB'), ('Osobní Gmail', 'přílohy do 25 MB', 'víc: odkaz na Disk'),
         ('Diktafon Galaxy', 'podržet >', 'Sdílet'), ('TalkSafe', 'sdílet z aplikace', 'vystřihnout jen část')]),
 'hi': ('गाइड · भेजना', 'Android से लंबी वॉइस रिकॉर्डिंग कैसे भेजें', 'भेजने का तरीका सीमा तय करता है।', 'भेजना · TalkSafe',
        [('WhatsApp', 'Document के रूप में', '2 GB तक'), ('पर्सनल Gmail', '25 MB तक अटैचमेंट', 'बड़ी: Drive लिंक'),
         ('Galaxy Voice Recorder', 'दबाकर रखें >', 'Share'), ('TalkSafe', 'ऐप से शेयर', 'सिर्फ़ ज़रूरी हिस्सा')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('send-voice-recording', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
