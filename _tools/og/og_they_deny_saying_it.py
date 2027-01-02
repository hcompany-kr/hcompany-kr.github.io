"""상대가 말을 바꿀 때 글(ref they-deny-saying-it) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_they_deny_saying_it.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 대화', '상대가<br>말을 바꿀 때', '「그런 말 한 적 없다」는 말을 들었다면', '무엇을 남길 수 있나',
        [('확인 문자', '지금 바로', '둘 다 본 글'), ('날짜 적은 메모', '기억날 때', '그때의 이해'), ('TalkSafe', '정해 둔 단어 감지', '30초 전부터')]),
 'en': ('HOW-TO · CONVERSATIONS', '“I never<br>said that”', 'When someone denies what they said', 'What you can keep',
        [('Confirming message', 'now', 'text you both saw'), ('Dated note', 'while it’s fresh', 'what you understood'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · 会話', '言った言わない<br>になったとき', '「そんなこと言ってない」と言われたら', '残せるもの',
        [('確認メッセージ', '今すぐ', '二人とも見た文'), ('日付入りメモ', '覚えているうちに', '当時の理解'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · CONVERSACIONES', '«Yo nunca<br>dije eso»', 'Cuando alguien niega lo que dijo', 'Qué puedes conservar',
        [('Mensaje', 'ahora mismo', 'lo vieron los dos'), ('Nota con fecha', 'cuanto antes', 'lo que entendiste'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · CONVERSAZIONI', '«Non l’ho<br>mai detto»', 'Quando qualcuno nega quello che ha detto', 'Che cosa puoi conservare',
        [('Messaggio', 'subito', 'visto da entrambi'), ('Nota con data', 'prima possibile', 'ciò che avevi capito'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · GESPRÄCHE', '„Das habe ich<br>nie gesagt“', 'Wenn jemand Gesagtes abstreitet', 'Was bleiben kann',
        [('Nachricht', 'sofort', 'beide sahen sie'), ('Notiz mit Datum', 'möglichst früh', 'damals verstanden'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · CONVERSATIONS', '« Je n’ai jamais<br>dit ça »', 'Quand quelqu’un nie ce qu’il a dit', 'Ce que vous pouvez garder',
        [('Message', 'tout de suite', 'vu par les deux'), ('Note datée', 'au plus tôt', 'ce que vous aviez compris'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · KONUŞMALAR', '“Ben öyle bir şey<br>demedim”', 'Biri söylediğini inkar ettiğinde', 'Elinizde ne kalabilir',
        [('Teyit mesajı', 'hemen', 'ikiniz de gördünüz'), ('Tarihli not', 'unutmadan', 'o günkü anlayışınız'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · CONVERSAS', '“Eu nunca<br>disse isso”', 'Quando alguém nega o que disse', 'O que dá para guardar',
        [('Mensagem', 'agora mesmo', 'os dois viram'), ('Nota com data', 'quanto antes', 'o que você entendeu'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · ROZMOWY', '„Nigdy tego<br>nie mówiłem”', 'Gdy ktoś zaprzecza swoim słowom', 'Co można zachować',
        [('Wiadomość', 'od razu', 'widziały obie strony'), ('Notatka z datą', 'jak najszybciej', 'ówczesne ustalenia'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · GESPREKKEN', '‘Dat heb ik<br>nooit gezegd’', 'Als iemand ontkent wat er is gezegd', 'Wat je kunt bewaren',
        [('Bericht', 'nu meteen', 'allebei gezien'), ('Notitie met datum', 'zo snel mogelijk', 'wat je begreep'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · ROZHOVORY', '„To jsem nikdy<br>neřekl“', 'Když někdo popírá, co řekl', 'Co lze uchovat',
        [('Zpráva', 'hned teď', 'viděli ji oba'), ('Poznámka s datem', 'co nejdřív', 'tehdejší chápání'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · बातचीत', '“मैंने ऐसा<br>कभी नहीं कहा”', 'कोई अपनी कही बात से मुकर जाए तो', 'क्या सहेज सकते हैं',
        [('पुष्टि का मैसेज', 'अभी', 'दोनों ने देखा'), ('तारीख़ वाला नोट', 'जल्द से जल्द', 'तब की समझ'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('they-deny-saying-it', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
