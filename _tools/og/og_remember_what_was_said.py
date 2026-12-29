"""들은 말을 남기는 법 글(ref remember-what-was-said) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_remember_what_was_said.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 대화', '들은 말을 자꾸<br>잊어버릴 때', '놓치지 않고 남기는 법', '들은 말을 남기는 방법',
        [('되풀이해 말하기', '그 자리에서', '뜻을 확인'), ('1분 메모', '대화 직후', '기억나는 만큼'), ('TalkSafe', '정해 둔 단어 감지', '30초 전부터')]),
 'en': ('HOW-TO · CONVERSATIONS', 'Forget what<br>people tell you?', 'How to keep what was said', 'Ways to keep it',
        [('Say it back', 'on the spot', 'meaning confirmed'), ('One-minute note', 'right after', 'what you still know'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · 会話', '言われたことを<br>すぐ忘れるとき', '会話の内容を残しておく方法', '言われたことの残し方',
        [('言い直す', 'その場で', '意味を確認'), ('1分メモ', '会話の直後', '覚えている分'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · CONVERSACIONES', '¿Se te olvida<br>lo que te dicen?', 'Cómo conservar lo que se habló', 'Maneras de conservarlo',
        [('Repetirlo', 'en el momento', 'sentido confirmado'), ('Un minuto', 'justo después', 'lo que recuerdas'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · CONVERSAZIONI', 'Dimentichi quello<br>che ti dicono?', 'Come conservare ciò che è stato detto', 'Modi per conservarlo',
        [('Ripeterlo', 'sul momento', 'senso confermato'), ('Un minuto', 'subito dopo', 'ciò che ricordi'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · GESPRÄCHE', 'Vergessen, was man Ihnen sagt?', 'So bleibt Gesagtes erhalten', 'Wege, es festzuhalten',
        [('Wiederholen', 'sofort', 'Sinn bestätigt'), ('Eine Minute', 'direkt danach', 'was Sie noch wissen'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · CONVERSATIONS', 'Vous oubliez<br>ce qu’on vous dit ?', 'Comment garder ce qui a été dit', 'Façons de le garder',
        [('Reformuler', 'sur le moment', 'sens confirmé'), ('Une minute', 'juste après', 'ce qui vous reste'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · KONUŞMALAR', 'Size söylenenleri<br>unutuyor musunuz?', 'Söylenenler nasıl saklanır', 'Saklamanın yolları',
        [('Tekrarlamak', 'o anda', 'anlam teyit edilir'), ('Bir dakika', 'hemen sonra', 'hatırladıklarınız'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · CONVERSAS', 'Esquece o que<br>falam para você?', 'Como guardar o que foi dito', 'Jeitos de guardar',
        [('Repetir', 'na hora', 'sentido confirmado'), ('Um minuto', 'logo depois', 'o que você lembra'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · ROZMOWY', 'Zapominasz,<br>co ktoś ci powiedział?', 'Jak zachować to, co usłyszysz', 'Jak to zachować',
        [('Powtórzenie', 'od razu', 'sens potwierdzony'), ('Minuta notatek', 'tuż po', 'co pamiętasz'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · GESPREKKEN', 'Vergeet je wat mensen vertellen?', 'Hoe je bewaart wat er is gezegd', 'Manieren om te bewaren',
        [('Herhalen', 'meteen', 'betekenis bevestigd'), ('Eén minuut', 'direct erna', 'wat je nog weet'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · ROZHOVORY', 'Zapomínáte, co vám kdo řekl?', 'Jak uchovat, co zaznělo', 'Jak to uchovat',
        [('Zopakovat', 'hned', 'smysl potvrzen'), ('Minuta zápisu', 'hned poté', 'co si pamatujete'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · बातचीत', 'लोगों की कही बात<br>भूल जाते हैं?', 'कही गई बात कैसे सहेजें', 'सहेजने के तरीके',
        [('दोहराना', 'उसी समय', 'मतलब पक्का'), ('एक मिनट', 'ठीक बाद', 'जितना याद है'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('remember-what-was-said', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
