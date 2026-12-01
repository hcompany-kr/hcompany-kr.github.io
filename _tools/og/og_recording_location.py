"""안드로이드 녹음 파일 저장 위치 글(ref recording-location) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_recording_location.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS

C = {
 'ko': ('사용법 · 저장 위치', '안드로이드 녹음 파일, 어디에 저장될까', '녹음한 앱이 위치를 정합니다.', '저장 위치 · TalkSafe',
        [('갤럭시 음성 녹음', '내 파일 >', 'Recordings'), ('갤럭시 통화 녹음', '전화 앱 설정 >', '녹음된 통화'),
         ('픽셀 녹음 앱', '원본은 앱 안', '다른 앱용 사본'), ('TalkSafe', '앱 안의 목록', '앱에서 바로 공유')]),
 'en': ('HOW-TO · STORAGE', 'Where are voice recordings stored on Android?', 'The app that recorded it decides.', 'Storage · TalkSafe',
        [('Galaxy Voice Recorder', 'My Files >', 'Recordings'), ('Galaxy call recording', 'Phone settings >', 'Recorded calls'),
         ('Pixel Recorder', 'original in the app', 'a copy for other apps'), ('TalkSafe', 'list inside the app', 'share from the app')]),
 'ja': ('使い方 · 保存先', 'Androidの録音ファイル<br>どこに保存される？', '録音したアプリが保存先を決めます。', '保存先 · TalkSafe',
        [('Galaxyボイスレコーダー', 'マイファイル >', 'Recordings'), ('Galaxyの通話録音', '電話アプリの設定 >', '録音した通話'),
         ('Pixelレコーダー', '原本はアプリ内', 'ほかのアプリ用のコピー'), ('TalkSafe', 'アプリ内の一覧', 'アプリからすぐ共有')]),
 'es': ('GUÍA · ALMACENAMIENTO', '¿Dónde se guardan las grabaciones en Android?', 'Lo decide la app que grabó.', 'Almacenamiento · TalkSafe',
        [('Grabadora de voz Galaxy', 'Mis archivos >', 'Recordings'), ('Llamadas grabadas Galaxy', 'ajustes de Teléfono >', 'Llamadas grabadas'),
         ('Grabadora de Pixel', 'original en la app', 'copia para otras apps'), ('TalkSafe', 'lista en la app', 'compartir desde la app')]),
 'it': ('GUIDA · ARCHIVIAZIONE', 'Dove vengono salvate le registrazioni su Android?', 'Lo decide l’app che ha registrato.', 'Archiviazione · TalkSafe',
        [('Registratore vocale Galaxy', 'Archivio >', 'Recordings'), ('Chiamate registrate Galaxy', 'impostazioni Telefono >', 'Chiamate registrate'),
         ('Registratore Pixel', 'originale nell’app', 'copia per altre app'), ('TalkSafe', 'elenco nell’app', 'condividi dall’app')]),
 'de': ('ANLEITUNG · SPEICHERORT', 'Wo werden Sprachaufnahmen auf Android gespeichert?', 'Das entscheidet die App, die aufgenommen hat.', 'Speicherort · TalkSafe',
        [('Galaxy-Sprachrekorder', 'Eigene Dateien >', 'Recordings'), ('Galaxy-Anrufaufnahme', 'Telefon-Einstellungen >', 'Aufgezeichnete Anrufe'),
         ('Pixel-Rekorder', 'Original in der App', 'Kopie für andere Apps'), ('TalkSafe', 'Liste in der App', 'aus der App teilen')]),
 'fr': ('GUIDE · EMPLACEMENT', 'Où sont stockés les enregistrements sur Android ?', 'C’est l’appli qui a enregistré qui décide.', 'Emplacement · TalkSafe',
        [('Enregistreur vocal Galaxy', 'Mes fichiers >', 'Recordings'), ('Appels enregistrés Galaxy', 'paramètres Téléphone >', 'Appels enregistrés'),
         ('Enregistreur Pixel', 'original dans l’appli', 'copie pour les autres'), ('TalkSafe', 'liste dans l’appli', 'partager depuis l’appli')]),
 'tr': ('REHBER · KAYIT YERİ', 'Android’de ses kayıtları nereye kaydedilir?', 'Kaydı yapan uygulama belirler.', 'Kayıt yeri · TalkSafe',
        [('Galaxy Ses Kaydedici', 'Dosyalarım >', 'Recordings'), ('Galaxy arama kaydı', 'Telefon ayarları >', 'Kaydedilen aramalar'),
         ('Pixel Kaydedici', 'aslı uygulamada', 'diğer uygulamalar için kopya'), ('TalkSafe', 'uygulamadaki liste', 'uygulamadan paylaşın')]),
 'pt-br': ('GUIA · ARMAZENAMENTO', 'Onde ficam as gravações de voz no Android?', 'Quem decide é o app que gravou.', 'Armazenamento · TalkSafe',
        [('Gravador de Voz Galaxy', 'Meus Arquivos >', 'Recordings'), ('Chamadas gravadas Galaxy', 'configurações do Telefone >', 'Chamadas gravadas'),
         ('Gravador do Pixel', 'original no app', 'cópia para outros apps'), ('TalkSafe', 'lista no app', 'compartilhe pelo app')]),
 'pl': ('PORADNIK · MIEJSCE ZAPISU', 'Gdzie zapisują się nagrania na Androidzie?', 'Decyduje aplikacja, która nagrywała.', 'Miejsce zapisu · TalkSafe',
        [('Dyktafon Galaxy', 'Moje pliki >', 'Recordings'), ('Nagrane rozmowy Galaxy', 'ustawienia Telefonu >', 'Nagrane połączenia'),
         ('Rejestrator Pixel', 'oryginał w aplikacji', 'kopia dla innych aplikacji'), ('TalkSafe', 'lista w aplikacji', 'udostępnij z aplikacji')]),
 'nl': ('HANDLEIDING · OPSLAG', 'Waar worden spraakopnames op Android opgeslagen?', 'De app die opnam, bepaalt het.', 'Opslag · TalkSafe',
        [('Galaxy Spraakrecorder', 'Mijn bestanden >', 'Recordings'), ('Galaxy gespreksopname', 'Telefoon-instellingen >', 'Opgenomen gesprekken'),
         ('Pixel Recorder', 'origineel in de app', 'kopie voor andere apps'), ('TalkSafe', 'lijst in de app', 'delen vanuit de app')]),
 'cs': ('NÁVOD · ÚLOŽIŠTĚ', 'Kam se na Androidu ukládají nahrávky?', 'Rozhoduje aplikace, která nahrávala.', 'Úložiště · TalkSafe',
        [('Diktafon Galaxy', 'Moje soubory >', 'Recordings'), ('Nahrané hovory Galaxy', 'nastavení Telefonu >', 'Nahrané hovory'),
         ('Záznamník Pixel', 'originál v aplikaci', 'kopie pro jiné aplikace'), ('TalkSafe', 'seznam v aplikaci', 'sdílet z aplikace')]),
 'hi': ('गाइड · सेव होने की जगह', 'Android में वॉइस रिकॉर्डिंग कहाँ सेव होती है?', 'रिकॉर्ड करने वाला ऐप जगह तय करता है।', 'सेव की जगह · TalkSafe',
        [('Galaxy Voice Recorder', 'My Files >', 'Recordings'), ('Galaxy कॉल रिकॉर्डिंग', 'Phone सेटिंग >', 'Recorded calls'),
         ('Pixel Recorder', 'ओरिजिनल ऐप में', 'दूसरे ऐप के लिए कॉपी'), ('TalkSafe', 'ऐप के अंदर सूची', 'ऐप से शेयर')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('recording-location', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
