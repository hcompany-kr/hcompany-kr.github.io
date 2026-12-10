"""안드로이드 녹음하는 법 글(ref record-audio-android) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_record_audio_android.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 녹음하기', '안드로이드 휴대폰으로 녹음하는 법', '녹음 앱은 이미 휴대폰에 있습니다.', '녹음 앱 · TalkSafe',
        [('갤럭시', '음성 녹음 · 삼성 폴더', '녹음 버튼'), ('픽셀', '녹음 앱', '최대 18시간'),
         ('모토로라', 'Recorder 앱', '녹음 아이콘'), ('TalkSafe', '정해 둔 단어 감지', '지나간 30초부터')]),
 'en': ('HOW-TO · RECORDING', 'How to record audio on an Android phone', 'The recorder is already on your phone.', 'Recorder apps · TalkSafe',
        [('Galaxy', 'Voice Recorder · Samsung folder', 'tap Record'), ('Pixel', 'Recorder', 'up to 18 hours'),
         ('Motorola', 'Recorder', 'record icon'), ('TalkSafe', 'a word you set', 'past 30 s kept')]),
 'ja': ('使い方 · 録音', 'Androidスマホで<br>録音する方法', '録音アプリは、もうスマホに入っています。', '録音アプリ · TalkSafe',
        [('Galaxy', 'ボイスレコーダー', '録音ボタン'), ('Pixel', 'レコーダー', '最大18時間'),
         ('モトローラ', 'Recorder', '録音アイコン'), ('TalkSafe', '設定した言葉を検知', '直前の30秒から')]),
 'es': ('GUÍA · GRABAR', 'Cómo grabar audio en un móvil Android', 'La grabadora ya está en tu móvil.', 'Grabadoras · TalkSafe',
        [('Galaxy', 'Grabadora de voz', 'pulsar Grabar'), ('Pixel', 'Grabadora', 'hasta 18 horas'),
         ('Motorola', 'Recorder', 'icono de grabar'), ('TalkSafe', 'una palabra que eliges', 'con los 30 s previos')]),
 'it': ('GUIDA · REGISTRARE', 'Come registrare audio con un telefono Android', 'Il registratore è già sul tuo telefono.', 'Registratori · TalkSafe',
        [('Galaxy', 'Registratore vocale', 'tocca Registra'), ('Pixel', 'Registratore', 'fino a 18 ore'),
         ('Motorola', 'Recorder', 'icona registra'), ('TalkSafe', 'una parola scelta', 'con i 30 s prima')]),
 'de': ('ANLEITUNG · AUFNEHMEN', 'Mit dem Android-Handy Audio aufnehmen', 'Der Rekorder ist schon auf Ihrem Handy.', 'Rekorder-Apps · TalkSafe',
        [('Galaxy', 'Sprachrekorder', 'Aufnehmen tippen'), ('Pixel', 'Rekorder', 'bis 18 Stunden'),
         ('Motorola', 'Recorder', 'Aufnahme-Symbol'), ('TalkSafe', 'festgelegtes Wort', 'mit 30 s davor')]),
 'fr': ('GUIDE · ENREGISTRER', 'Enregistrer un audio avec un téléphone Android', 'L’enregistreur est déjà sur votre téléphone.', 'Enregistreurs · TalkSafe',
        [('Galaxy', 'Enregistreur vocal', 'toucher Enregistrer'), ('Pixel', 'Enregistreur', 'jusqu’à 18 heures'),
         ('Motorola', 'Recorder', 'icône d’enregistrement'), ('TalkSafe', 'un mot choisi', 'avec les 30 s d’avant')]),
 'tr': ('REHBER · KAYIT', 'Android telefonda ses kaydı nasıl yapılır?', 'Kayıt uygulaması zaten telefonunuzda.', 'Kayıt uygulamaları · TalkSafe',
        [('Galaxy', 'Ses Kaydedici', 'Kaydet’e dokunun'), ('Pixel', 'Kaydedici', '18 saate kadar'),
         ('Motorola', 'Recorder', 'kayıt simgesi'), ('TalkSafe', 'belirlenen kelime', 'önceki 30 sn dahil')]),
 'pt-br': ('GUIA · GRAVAR', 'Como gravar áudio no celular Android', 'O gravador já está no seu celular.', 'Gravadores · TalkSafe',
        [('Galaxy', 'Gravador de Voz', 'tocar em Gravar'), ('Pixel', 'Gravador', 'até 18 horas'),
         ('Motorola', 'Recorder', 'ícone de gravar'), ('TalkSafe', 'uma palavra escolhida', 'com os 30 s antes')]),
 'pl': ('PORADNIK · NAGRYWANIE', 'Jak nagrać dźwięk telefonem z Androidem', 'Dyktafon już jest w twoim telefonie.', 'Dyktafony · TalkSafe',
        [('Galaxy', 'Dyktafon', 'dotknij Nagraj'), ('Pixel', 'Rejestrator', 'do 18 godzin'),
         ('Motorola', 'Recorder', 'ikona nagrywania'), ('TalkSafe', 'wybrane słowo', 'z 30 s wcześniej')]),
 'nl': ('HANDLEIDING · OPNEMEN', 'Audio opnemen met een Android-telefoon', 'De recorder staat al op je telefoon.', 'Recorders · TalkSafe',
        [('Galaxy', 'Spraakrecorder', 'tik op Opnemen'), ('Pixel', 'Recorder', 'tot 18 uur'),
         ('Motorola', 'Recorder', 'opnamepictogram'), ('TalkSafe', 'een gekozen woord', 'met 30 s ervoor')]),
 'cs': ('NÁVOD · NAHRÁVÁNÍ', 'Jak nahrávat zvuk telefonem s Androidem', 'Diktafon už v telefonu máte.', 'Diktafony · TalkSafe',
        [('Galaxy', 'Diktafon', 'klepnout na Nahrát'), ('Pixel', 'Záznamník', 'až 18 hodin'),
         ('Motorola', 'Recorder', 'ikona nahrávání'), ('TalkSafe', 'zvolené slovo', 's 30 s předtím')]),
 'hi': ('गाइड · रिकॉर्डिंग', 'Android फ़ोन से ऑडियो कैसे रिकॉर्ड करें', 'रिकॉर्डर आपके फ़ोन में पहले से है।', 'रिकॉर्डर ऐप · TalkSafe',
        [('Galaxy', 'Voice Recorder', 'Record टैप करें'), ('Pixel', 'Recorder', '18 घंटे तक'),
         ('Motorola', 'Recorder', 'रिकॉर्ड आइकन'), ('TalkSafe', 'चुना हुआ शब्द', 'पहले के 30 सेकंड सहित')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('record-audio-android', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
