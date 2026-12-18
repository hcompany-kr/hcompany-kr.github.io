"""녹음 시간 한도 글(ref recording-time-limit) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_recording_time_limit.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 안드로이드', '안드로이드는 한 번에<br>몇 시간까지 녹음될까?', '녹음 앱별 녹음 시간 한도', '공식 도움말·앱 설명 기준 · TalkSafe',
        [('픽셀', '구글 녹음', '최대 18시간'), ('갤럭시', '삼성 음성 녹음', '한도 미공개'),
         ('Smart Voice Recorder', '저장 공간에 따라', '파일당 약 2GB'), ('TalkSafe', '정해 둔 단어 감지', '지나간 30초부터')]),
 'en': ('HOW-TO · ANDROID', 'How long can you record audio on Android?', 'Recording time limits by app', 'From official help and listings · TalkSafe',
        [('Pixel', 'Google Recorder', 'up to 18 hours'), ('Galaxy', 'Samsung Voice Recorder', 'not published'),
         ('Smart Voice Recorder', 'depends on storage', '~2 GB per file'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · Android', 'Androidは1回で<br>何時間まで録音できる？', '録音アプリ別の録音時間の上限', '公式ヘルプ・アプリ説明より · TalkSafe',
        [('Pixel', 'Google レコーダー', '最大18時間'), ('Galaxy', 'Samsung ボイスレコーダー', '上限は非公開'),
         ('Smart Voice Recorder', '空き容量しだい', '1ファイル約2GB'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · ANDROID', '¿Cuánto tiempo se puede grabar en Android?', 'Límite de tiempo de grabación por app', 'Según ayudas y fichas oficiales · TalkSafe',
        [('Pixel', 'Grabadora de Google', 'hasta 18 horas'), ('Galaxy', 'Grabadora de voz', 'no publicado'),
         ('Smart Voice Recorder', 'según almacenamiento', '~2 GB por archivo'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · ANDROID', 'Quanto si può registrare con Android?', 'Limite di tempo di registrazione per app', 'Da guide e schede ufficiali · TalkSafe',
        [('Pixel', 'Registratore di Google', 'fino a 18 ore'), ('Galaxy', 'Registratore vocale', 'non pubblicato'),
         ('Smart Voice Recorder', 'in base allo spazio', '~2 GB per file'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · ANDROID', 'Wie lange kann man mit dem Android-Handy aufnehmen?', 'Aufnahmedauer je nach App', 'Laut offizieller Hilfe · TalkSafe',
        [('Pixel', 'Googles Rekorder', 'bis 18 Stunden'), ('Galaxy', 'Sprachrekorder', 'nicht veröffentlicht'),
         ('Smart Voice Recorder', 'je nach Speicher', '~2 GB pro Datei'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · ANDROID', 'Combien de temps peut-on enregistrer sur Android ?', 'Durée maximale par appli', 'D’après les aides officielles · TalkSafe',
        [('Pixel', 'Enregistreur de Google', 'jusqu’à 18 h'), ('Galaxy', 'Enregistreur vocal', 'non publié'),
         ('Smart Voice Recorder', 'selon le stockage', '~2 Go par fichier'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · ANDROID', 'Android’de tek seferde kaç saat kayıt yapılır?', 'Uygulamaya göre kayıt süresi sınırı', 'Resmi yardım ve açıklamalara göre · TalkSafe',
        [('Pixel', 'Google Kaydedici', '18 saate kadar'), ('Galaxy', 'Ses Kaydedici', 'yayımlanmadı'),
         ('Smart Voice Recorder', 'depolamaya göre', 'dosya başı ~2 GB'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · ANDROID', 'Quanto tempo o gravador do Android grava?', 'Limite de tempo de gravação por app', 'Segundo ajudas e páginas oficiais · TalkSafe',
        [('Pixel', 'Gravador do Google', 'até 18 horas'), ('Galaxy', 'Gravador de Voz', 'não publicado'),
         ('Smart Voice Recorder', 'conforme o armazenamento', '~2 GB por arquivo'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · ANDROID', 'Ile godzin można nagrywać na Androidzie?', 'Limit czasu nagrywania według aplikacji', 'Wg oficjalnej pomocy · TalkSafe',
        [('Pixel', 'Rejestrator Google', 'do 18 godzin'), ('Galaxy', 'Dyktafon Samsunga', 'nie podano'),
         ('Smart Voice Recorder', 'zależnie od pamięci', '~2 GB na plik'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · ANDROID', 'Hoe lang kun je opnemen op Android?', 'Maximale opnameduur per app', 'Volgens officiële hulp · TalkSafe',
        [('Pixel', 'Googles Recorder', 'tot 18 uur'), ('Galaxy', 'Spraakrecorder', 'niet gepubliceerd'),
         ('Smart Voice Recorder', 'afhankelijk van opslag', '~2 GB per bestand'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · ANDROID', 'Jak dlouho lze nahrávat na Androidu?', 'Limit délky nahrávání podle aplikace', 'Podle oficiální nápovědy · TalkSafe',
        [('Pixel', 'Záznamník Google', 'až 18 hodin'), ('Galaxy', 'Diktafon Samsung', 'nezveřejněno'),
         ('Smart Voice Recorder', 'podle úložiště', '~2 GB na soubor'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · Android', 'Android में एक बार में कितने घंटे रिकॉर्डिंग?', 'ऐप के हिसाब से रिकॉर्डिंग समय की सीमा', 'आधिकारिक हेल्प के अनुसार · TalkSafe',
        [('Pixel', 'Google Recorder', '18 घंटे तक'), ('Galaxy', 'Samsung Voice Recorder', 'प्रकाशित नहीं'),
         ('Smart Voice Recorder', 'स्टोरेज के हिसाब से', 'फ़ाइल ~2 GB'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('recording-time-limit', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
