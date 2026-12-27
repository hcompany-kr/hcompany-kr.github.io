"""소리 감지 녹음 글(ref voice-activated-recorder) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_voice_activated_recorder.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 휴대폰', '소리가 나면<br>자동으로 녹음하는 법', '음성 감지와 단어 감지의 차이', '무엇이 녹음을 시작시키나',
        [('소리 감지', '기준보다 큰 소리', '소리마다 한 토막'), ('무음 건너뛰기', '직접 누름', '조용한 구간 제외'), ('TalkSafe', '정해 둔 단어 감지', '30초 전부터')]),
 'en': ('HOW-TO · ANDROID', 'Voice-activated recording on Android', 'When a word beats sound', 'What starts the recording',
        [('Sound detection', 'above a set level', 'a clip per sound'), ('Skip silence', 'you tap record', 'quiet parts out'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · ANDROID', '音がしたら<br>自動で録音する方法', '音声起動と単語検知の違い', '録音を始めるきっかけ',
        [('音の検知', '基準より大きい音', '音ごとに一つ'), ('無音スキップ', '自分で押す', '静かな部分を除く'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · ANDROID', 'Grabadora<br>activada por voz', 'Cuándo conviene más una palabra', 'Qué inicia la grabación',
        [('Sonido', 'supera un nivel', 'un trozo por ruido'), ('Sin silencios', 'pulsas grabar', 'quita las pausas'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · ANDROID', 'Registratore ad attivazione vocale', 'Quando è meglio una parola', 'Cosa avvia la registrazione',
        [('Suono', 'sopra una soglia', 'un file per rumore'), ('Salta silenzi', 'premi registra', 'senza pause'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · ANDROID', 'Aufnahme mit Sprach&shy;aktivierung', 'Wann ein Wort besser ist', 'Was die Aufnahme startet',
        [('Geräusch', 'über einem Wert', 'je Geräusch eine Datei'), ('Ohne Stille', 'Sie tippen', 'Pausen fehlen'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · ANDROID', 'Enregistreur à activation vocale', 'Quand un mot vaut mieux', 'Ce qui lance l’enregistrement',
        [('Son', 'au-dessus d’un seuil', 'un extrait par bruit'), ('Sans silences', 'vous appuyez', 'pauses retirées'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · ANDROID', 'Sesle etkinleşen<br>ses kaydı', 'Ne zaman kelime daha iyi', 'Kaydı ne başlatır',
        [('Ses algılama', 'eşiği aşan ses', 'her ses ayrı'), ('Sessizliği atla', 'siz basarsınız', 'sessiz yerler yok'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · ANDROID', 'Gravador<br>ativado por voz', 'Quando uma palavra é melhor', 'O que inicia a gravação',
        [('Som', 'acima de um nível', 'um trecho por som'), ('Sem silêncio', 'você toca', 'tira as pausas'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · ANDROID', 'Dyktafon aktywowany głosem', 'Kiedy lepsze jest słowo', 'Co uruchamia nagrywanie',
        [('Dźwięk', 'powyżej progu', 'plik na każdy hałas'), ('Bez ciszy', 'start ręczny', 'bez cichych miejsc'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · ANDROID', 'Spraakgestuurde opname', 'Wanneer een woord beter werkt', 'Wat de opname start',
        [('Geluid', 'boven een niveau', 'fragment per geluid'), ('Zonder stilte', 'jij tikt', 'stiltes weg'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · ANDROID', 'Diktafon aktivovaný hlasem', 'Kdy je lepší slovo', 'Co nahrávání spustí',
        [('Zvuk', 'nad hranicí', 'úsek pro každý hluk'), ('Bez ticha', 'klepnete sami', 'bez tichých míst'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · ANDROID', 'आवाज़ आते ही रिकॉर्डिंग कैसे शुरू करें', 'शब्द कब बेहतर है', 'रिकॉर्डिंग किससे शुरू होती है',
        [('आवाज़', 'तय सीमा से तेज़', 'हर आवाज़ अलग'), ('चुप्पी हटाना', 'आप दबाते हैं', 'शांत हिस्से नहीं'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('voice-activated-recorder', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
