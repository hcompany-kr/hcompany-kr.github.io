"""잠금화면에서 녹음 시작 글(ref record-from-lock-screen) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_record_from_lock_screen.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 안드로이드', '잠금화면에서<br>바로 녹음 시작하는 법', '갤럭시·픽셀·TalkSafe 비교', '공식 안내 기준 · TalkSafe',
        [('갤럭시', '잠금화면 위젯', '누른 순간부터'), ('픽셀', '빠른 설정 타일', '누른 순간부터'), ('TalkSafe', '정해 둔 단어 감지', '30초 전부터')]),
 'en': ('HOW-TO · ANDROID', 'How to start recording from the lock screen', 'Galaxy, Pixel and TalkSafe compared', 'From official help · TalkSafe',
        [('Galaxy', 'lock screen widget', 'from the tap'), ('Pixel', 'Quick Settings tile', 'from the tap'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · Android', 'ロック画面から<br>すぐ録音を始める方法', 'Galaxy・Pixel・TalkSafeを比較', '公式案内より · TalkSafe',
        [('Galaxy', 'ロック画面ウィジェット', '押した時から'), ('Pixel', 'クイック設定タイル', '押した時から'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · ANDROID', 'Cómo grabar audio con la pantalla bloqueada', 'Galaxy, Pixel y TalkSafe', 'Según ayudas oficiales · TalkSafe',
        [('Galaxy', 'widget de bloqueo', 'desde el toque'), ('Pixel', 'Ajustes rápidos', 'desde el toque'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · ANDROID', 'Registrare audio con lo schermo bloccato', 'Galaxy, Pixel e TalkSafe', 'Da guide ufficiali · TalkSafe',
        [('Galaxy', 'widget di blocco', 'dal tocco'), ('Pixel', 'Impostazioni rapide', 'dal tocco'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · ANDROID', 'Aufnahme vom Sperrbildschirm starten', 'Galaxy, Pixel und TalkSafe', 'Laut offizieller Hilfe · TalkSafe',
        [('Galaxy', 'Sperrbildschirm-Widget', 'ab dem Tippen'), ('Pixel', 'Schnelleinstellungen', 'ab dem Tippen'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · ANDROID', 'Enregistrer un audio depuis l’écran verrouillé', 'Galaxy, Pixel et TalkSafe', 'D’après les aides officielles · TalkSafe',
        [('Galaxy', 'widget de verrouillage', 'dès l’appui'), ('Pixel', 'Réglages rapides', 'dès l’appui'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · ANDROID', 'Kilit ekranından ses kaydı nasıl başlatılır', 'Galaxy, Pixel ve TalkSafe', 'Resmi yardıma göre · TalkSafe',
        [('Galaxy', 'kilit ekranı widget’ı', 'dokununca'), ('Pixel', 'Hızlı Ayarlar', 'dokununca'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · ANDROID', 'Como gravar áudio com a tela bloqueada', 'Galaxy, Pixel e TalkSafe', 'Segundo ajudas oficiais · TalkSafe',
        [('Galaxy', 'widget de bloqueio', 'desde o toque'), ('Pixel', 'Config. rápidas', 'desde o toque'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · ANDROID', 'Jak nagrywać przy zablokowanym ekranie', 'Galaxy, Pixel i TalkSafe', 'Wg oficjalnej pomocy · TalkSafe',
        [('Galaxy', 'widżet na blokadzie', 'od stuknięcia'), ('Pixel', 'Szybkie ustawienia', 'od stuknięcia'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · ANDROID', 'Opnemen vanaf het vergrendelscherm', 'Galaxy, Pixel en TalkSafe', 'Volgens officiële hulp · TalkSafe',
        [('Galaxy', 'vergrendelscherm-widget', 'vanaf de tik'), ('Pixel', 'Snelle instellingen', 'vanaf de tik'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · ANDROID', 'Jak nahrávat ze zamčené obrazovky', 'Galaxy, Pixel a TalkSafe', 'Podle oficiální nápovědy · TalkSafe',
        [('Galaxy', 'widget na zámku', 'od klepnutí'), ('Pixel', 'Rychlé nastavení', 'od klepnutí'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · Android', 'लॉक स्क्रीन से ऑडियो रिकॉर्डिंग कैसे शुरू करें', 'Galaxy, Pixel और TalkSafe', 'आधिकारिक हेल्प के अनुसार · TalkSafe',
        [('Galaxy', 'लॉक स्क्रीन विजेट', 'टैप के बाद से'), ('Pixel', 'Quick Settings टाइल', 'टैप के बाद से'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('record-from-lock-screen', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
