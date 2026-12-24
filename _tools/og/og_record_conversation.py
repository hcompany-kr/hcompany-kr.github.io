"""마주 앉은 대화 녹음 글(ref record-conversation) 13개 언어 표지 이미지.

사용법: /c/Users/user/miniconda3/python.exe _tools/og/og_record_conversation.py [lang ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from og_law import CSS, HI_CSS
from og_gen import render
from og_summary import T as SUM
from og_divorce import panel_text, TXT_CSS


C = {
 'ko': ('사용법 · 휴대폰', '마주 앉은 대화,<br>휴대폰으로 녹음하는 법', '약속된 자리부터 갑자기 시작된 이야기까지', '방법별 녹음 시작 시점',
        [('약속된 대화', '휴대폰은 두 사람 사이', '누른 순간부터'), ('갤럭시 인터뷰 모드', '마주 앉은 두 사람', '누른 순간부터'), ('TalkSafe', '정해 둔 단어 감지', '30초 전부터')]),
 'en': ('HOW-TO · PHONE', 'How to record an<br>in-person conversation', 'Planned, or suddenly important', 'What each recording contains',
        [('Planned talk', 'phone between you', 'from the tap'), ('Galaxy Interview', 'two people', 'from the tap'), ('TalkSafe', 'a word you set', 'from 30 s before')]),
 'ja': ('使い方 · スマホ', '対面の会話を<br>スマホで録音する方法', '約束した話も、急に始まった話も', '録音に入る範囲',
        [('約束した会話', 'スマホは二人の間', '押した時から'), ('Galaxy', 'インタビューモード', '押した時から'), ('TalkSafe', '決めた単語を検知', '30秒前から')]),
 'es': ('GUÍA · MÓVIL', 'Cómo grabar una<br>conversación<br>en persona', 'Prevista o de repente importante', 'Qué queda en cada grabación',
        [('Prevista', 'móvil entre los dos', 'desde el toque'), ('Galaxy', 'modo Entrevista', 'desde el toque'), ('TalkSafe', 'una palabra elegida', 'desde 30 s antes')]),
 'it': ('GUIDA · CELLULARE', 'Registrare una conversazione dal vivo', 'Prevista o importante all’improvviso', 'Cosa resta in ogni registrazione',
        [('Prevista', 'telefono tra voi due', 'dal tocco'), ('Galaxy', 'modalità Intervista', 'dal tocco'), ('TalkSafe', 'una parola scelta', 'da 30 s prima')]),
 'de': ('ANLEITUNG · HANDY', 'Gespräch mit dem Handy aufnehmen', 'Geplant oder plötzlich wichtig', 'Was die Aufnahme enthält',
        [('Geplant', 'Handy zwischen Ihnen', 'ab dem Tippen'), ('Galaxy', 'Interview-Modus', 'ab dem Tippen'), ('TalkSafe', 'festgelegtes Wort', 'ab 30 s davor')]),
 'fr': ('GUIDE · TÉLÉPHONE', 'Enregistrer une<br>conversation<br>en face à face', 'Prévue ou soudain importante', 'Ce que contient l’enregistrement',
        [('Prévue', 'téléphone entre vous', 'dès l’appui'), ('Galaxy', 'mode Entretien', 'dès l’appui'), ('TalkSafe', 'un mot choisi', 'dès 30 s avant')]),
 'tr': ('REHBER · TELEFON', 'Yüz yüze konuşma telefonla nasıl kaydedilir', 'Planlı ya da aniden önemli', 'Kayıtta ne kalır',
        [('Planlı konuşma', 'telefon ortada', 'dokununca'), ('Galaxy', 'Röportaj modu', 'dokununca'), ('TalkSafe', 'belirlenen kelime', '30 sn öncesinden')]),
 'pt-br': ('GUIA · CELULAR', 'Como gravar uma conversa pessoalmente', 'Marcada ou importante de repente', 'O que fica na gravação',
        [('Marcada', 'celular entre vocês', 'desde o toque'), ('Galaxy', 'modo Entrevista', 'desde o toque'), ('TalkSafe', 'uma palavra escolhida', 'desde 30 s antes')]),
 'pl': ('PORADNIK · TELEFON', 'Jak nagrać rozmowę na żywo telefonem', 'Umówioną lub nagle ważną', 'Co zostaje w nagraniu',
        [('Umówiona', 'telefon między wami', 'od stuknięcia'), ('Galaxy', 'tryb Wywiad', 'od stuknięcia'), ('TalkSafe', 'wybrane słowo', 'od 30 s wcześniej')]),
 'nl': ('HANDLEIDING · TELEFOON', 'Een gesprek opnemen met je telefoon', 'Afgesproken of ineens belangrijk', 'Wat er in de opname staat',
        [('Afgesproken', 'telefoon ertussen', 'vanaf de tik'), ('Galaxy', 'Interview-modus', 'vanaf de tik'), ('TalkSafe', 'een gekozen woord', 'vanaf 30 s ervoor')]),
 'cs': ('NÁVOD · MOBIL', 'Jak nahrát osobní rozhovor na mobil', 'Domluvený i náhle důležitý', 'Co zůstane v nahrávce',
        [('Domluvený', 'telefon mezi vámi', 'od klepnutí'), ('Galaxy', 'režim Rozhovor', 'od klepnutí'), ('TalkSafe', 'zvolené slovo', 'od 30 s předtím')]),
 'hi': ('गाइड · फ़ोन', 'आमने-सामने की बातचीत कैसे रिकॉर्ड करें', 'तय हो या अचानक अहम', 'रिकॉर्डिंग में क्या रहता है',
        [('तय बातचीत', 'फ़ोन दोनों के बीच', 'टैप के बाद से'), ('Galaxy', 'Interview मोड', 'टैप के बाद से'), ('TalkSafe', 'चुना हुआ शब्द', '30 सेकंड पहले से')]),
}

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for lang, (eyebrow, title, sub, cap, rows) in C.items():
        if only and lang not in only:
            continue
        t = dict(eyebrow=eyebrow, title=title, sub=sub, tagline=SUM[lang][3], panel=panel_text, cap=cap, rows=rows)
        extra = HI_CSS if lang == 'hi' else ("body{font-family:'Yu Gothic','Segoe UI',sans-serif;word-break:normal;line-break:strict}" if lang == 'ja' else '')
        render({('record-conversation', lang): t}, CSS + TXT_CSS + '.left{min-width:0}.right{min-width:0}.title{font-size:48px}' + extra)
