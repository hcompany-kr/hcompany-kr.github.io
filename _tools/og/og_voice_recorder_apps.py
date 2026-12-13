"""안드로이드 녹음 앱 비교 글(ref voice-recorder-apps) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_voice_recorder_apps.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('비교 · 녹음 앱', '안드로이드 녹음 앱, 상황별로 고르기', '녹음할 장면이 앱을 정합니다.', '녹음 앱 7개 · TalkSafe',
        [('강의·회의', '갤럭시 · 픽셀 기본 앱', '처음부터 끝까지'), ('받아쓰기', '픽셀 · Otter · Easy', '글로 옮기기'),
         ('잡음·음악', 'Dolby On', '자동 노이즈 감소'), ('TalkSafe', '정해 둔 단어 감지', '지나간 30초부터')]),
 'en': ('COMPARISON · RECORDER APPS', 'Best voice recorder app for Android, by situation', 'What you record decides the app.', '7 recorder apps · TalkSafe',
        [('Lectures', 'Galaxy · Pixel built-in', 'start to finish'), ('Transcripts', 'Pixel · Otter · Easy', 'as text'),
         ('Noise, music', 'Dolby On', 'auto noise reduction'), ('TalkSafe', 'a word you set', 'past 30 s kept')]),
 'ja': ('比較 · 録音アプリ', 'Androidの録音アプリ、<br>場面別の選び方', '録音する場面がアプリを決めます。', '録音アプリ7つ · TalkSafe',
        [('講義・会議', 'Galaxy・Pixel標準', '最初から最後まで'), ('文字起こし', 'Pixel・Otter・Easy', '文字にする'),
         ('雑音・音楽', 'Dolby On', '自動ノイズ低減'), ('TalkSafe', '設定した言葉を検知', '直前の30秒から')]),
 'es': ('COMPARATIVA · GRABADORAS', 'La mejor grabadora de voz para Android, según el caso', 'Lo que grabas decide la app.', '7 grabadoras · TalkSafe',
        [('Clases', 'Galaxy · Pixel integradas', 'de principio a fin'), ('Transcribir', 'Pixel · Otter · Easy', 'en texto'),
         ('Ruido, música', 'Dolby On', 'reducción de ruido'), ('TalkSafe', 'una palabra que eliges', 'con los 30 s previos')]),
 'it': ('CONFRONTO · REGISTRATORI', 'Il miglior registratore vocale per Android, caso per caso', 'Cosa registri decide l’app.', '7 registratori · TalkSafe',
        [('Lezioni', 'Galaxy · Pixel integrati', 'per intero'), ('Trascrivere', 'Pixel · Otter · Easy', 'in testo'),
         ('Rumore, musica', 'Dolby On', 'riduzione del rumore'), ('TalkSafe', 'una parola scelta', 'con i 30 s prima')]),
 'de': ('VERGLEICH · AUFNAHME-APPS', 'Beste Diktiergerät-App für Android, je nach Situation', 'Was Sie aufnehmen, entscheidet.', '7 Aufnahme-Apps · TalkSafe',
        [('Vorlesungen', 'Galaxy · Pixel vorinstalliert', 'von Anfang bis Ende'), ('Transkript', 'Pixel · Otter · Easy', 'als Text'),
         ('Lärm, Musik', 'Dolby On', 'Rauschunterdrückung'), ('TalkSafe', 'festgelegtes Wort', 'mit 30 s davor')]),
 'fr': ('COMPARATIF · ENREGISTREURS', 'Meilleur enregistreur vocal Android, selon la situation', 'Ce que vous enregistrez décide.', '7 applis · TalkSafe',
        [('Cours', 'Galaxy · Pixel intégrés', 'du début à la fin'), ('Transcrire', 'Pixel · Otter · Easy', 'en texte'),
         ('Bruit, musique', 'Dolby On', 'réduction du bruit'), ('TalkSafe', 'un mot choisi', 'avec les 30 s d’avant')]),
 'tr': ('KARŞILAŞTIRMA · KAYIT', 'Android için en iyi ses kayıt uygulaması, duruma göre', 'Ne kaydettiğiniz uygulamayı belirler.', '7 uygulama · TalkSafe',
        [('Ders, toplantı', 'Galaxy · Pixel yerleşik', 'baştan sona'), ('Yazıya dökme', 'Pixel · Otter · Easy', 'metin olarak'),
         ('Gürültü, müzik', 'Dolby On', 'gürültü azaltma'), ('TalkSafe', 'belirlenen kelime', 'önceki 30 sn dahil')]),
 'pt-br': ('COMPARAÇÃO · GRAVADORES', 'Melhor gravador de voz para Android, por situação', 'O que você grava decide o app.', '7 gravadores · TalkSafe',
        [('Aulas', 'Galaxy · Pixel nativos', 'do começo ao fim'), ('Transcrever', 'Pixel · Otter · Easy', 'em texto'),
         ('Ruído, música', 'Dolby On', 'redução de ruído'), ('TalkSafe', 'uma palavra escolhida', 'com os 30 s antes')]),
 'pl': ('PORÓWNANIE · DYKTAFONY', 'Najlepszy dyktafon na Androida, według sytuacji', 'To, co nagrywasz, wybiera aplikację.', '7 dyktafonów · TalkSafe',
        [('Wykłady', 'Galaxy · Pixel wbudowane', 'w całości'), ('Transkrypcja', 'Pixel · Otter · Easy', 'jako tekst'),
         ('Hałas, muzyka', 'Dolby On', 'redukcja szumów'), ('TalkSafe', 'wybrane słowo', 'z 30 s wcześniej')]),
 'nl': ('VERGELIJKING · RECORDERS', 'Beste spraakrecorder-app voor Android, per situatie', 'Wat je opneemt, bepaalt de app.', '7 opname-apps · TalkSafe',
        [('Colleges', 'Galaxy · Pixel ingebouwd', 'van begin tot eind'), ('Transcriptie', 'Pixel · Otter · Easy', 'als tekst'),
         ('Lawaai, muziek', 'Dolby On', 'ruisonderdrukking'), ('TalkSafe', 'een gekozen woord', 'met 30 s ervoor')]),
 'cs': ('SROVNÁNÍ · DIKTAFONY', 'Nejlepší diktafon pro Android podle situace', 'Co nahráváte, rozhoduje o aplikaci.', '7 diktafonů · TalkSafe',
        [('Přednášky', 'Galaxy · Pixel vestavěné', 'celé'), ('Přepis', 'Pixel · Otter · Easy', 'jako text'),
         ('Hluk, hudba', 'Dolby On', 'redukce šumu'), ('TalkSafe', 'zvolené slovo', 's 30 s předtím')]),
 'hi': ('तुलना · रिकॉर्डर ऐप', 'Android का सबसे अच्छा वॉइस रिकॉर्डर, हालात के हिसाब से', 'आप क्या रिकॉर्ड करते हैं, वही ऐप तय करता है।', '7 रिकॉर्डर ऐप · TalkSafe',
        [('लेक्चर', 'Galaxy · Pixel बिल्ट-इन', 'शुरू से आख़िर तक'), ('ट्रांसक्रिप्ट', 'Pixel · Otter · Easy', 'टेक्स्ट में'),
         ('शोर, संगीत', 'Dolby On', 'नॉइज़ रिडक्शन'), ('TalkSafe', 'चुना हुआ शब्द', 'पहले के 30 सेकंड सहित')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('voice-recorder-apps', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
