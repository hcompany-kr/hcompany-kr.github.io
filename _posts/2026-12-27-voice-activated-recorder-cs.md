---
lang: cs
ref: voice-activated-recorder
categories: cs
permalink: /blog/cs/voice-activated-recorder/
date: 2026-12-27
eyebrow: Návod
title: "Diktafon aktivovaný hlasem na Androidu: jak funguje a kdy je slovo lepší než zvuk"
description: "Aby Android sám nahrával, když se ozve zvuk, potřebujete samostatnou aplikaci aktivovanou hlasem a nastavenou hranici hlasitosti. Hodí se do tichých místností: mluvení ze spaní, chrápání. U rozhovorů se TalkSafe spustí po rozpoznání zvoleného slova a uloží i 30 sekund předtím."
image: /assets/img/og/voice-activated-recorder-cs.png
image_alt: "Diktafon aktivovaný hlasem na Androidu. Detekce zvuku: spustí se nad danou hlasitostí, soubor pro každý zvuk. Vynechání ticha: spouštíte sami, tiché úseky chybí. TalkSafe: spustí se zvoleným slovem, od 30 sekund předtím."
app: true
app_description: "Aplikace pro nahrávání zvuku na Android a iPhone, která sama začne nahrávat, když uslyší předem zvolené slovo. Při spuštění uloží i 30 sekund před začátkem."
faq:
  - q: "Jak nastavit, aby Android nahrával automaticky, když se ozve zvuk?"
    a: "Nainstalujte si nahrávací aplikaci aktivovanou hlasem a nastavte, od jaké hlasitosti se má spustit a po jak dlouhém tichu zastavit. Voice Activated Recorder na Google Play uvádí hranici od 1 do 100 a ticho od 1 do 40 sekund."
  - q: "Má diktafon Samsung aktivaci hlasem?"
    a: "Diktafon od Samsungu nahrává jen tehdy, když ho sami spustíte, a nemá pohotovostní režim. Uvedl to moderátor kanadské komunity Samsungu v únoru 2026. Pro spuštění zvukem potřebujete jinou aplikaci."
  - q: "Jaký je rozdíl mezi aktivací hlasem a vynecháním ticha?"
    a: "Při aktivaci hlasem se nahrávání spustí samo, jakmile zvuk překročí nastavenou úroveň. Vynechání ticha funguje až poté, co sami spustíte nahrávání: tiché úseky se do nahrávky neuloží."
  - q: "Existuje aplikace, která začne nahrávat po vyslovení slova?"
    a: "TalkSafe je nahrávací aplikace pro Android a iPhone, která spustí nahrávání po rozpoznání slova, které si zvolíte. Do stejného souboru se uloží i 30 sekund před slovem a nahrávání se spustí bez odemykání obrazovky."
  - q: "Proč se diktafon aktivovaný hlasem zapíná při každém hluku?"
    a: "Protože reaguje na hlasitost, ne na obsah. Sony v nápovědě ke svým diktafonům uvádí, že funkci VOR ovlivňují okolní zvuky, a doporučuje ji u důležitých nahrávek vypnout."
  - q: "Usekne aktivace hlasem první slova?"
    a: "Aplikace spouštěná zvukem začne až po překročení hranice. Několik sekund proto mlčte, pak promluvte a ověřte, zda je vaše první slovo v nahrávce. TalkSafe ukládá 30 sekund před rozpoznaným slovem, takže to, co zaznělo těsně před ním, v souboru je."
---

To, co jste chtěli zachytit, zazní často těsně předtím, než klepnete na nahrávání. A tak hledáte aplikaci, která se zapne sama. Propásnout tlačítko není nepozornost. Sledovat rozhovor a zároveň hlídat telefon je těžké pro každého.

Pak zjistíte, že aplikace „aktivované hlasem“ dělají dost různé věci. Některé se spustí, když se ozve zvuk. Jiné jen vynechávají ticho. Vybírá se snáz, když nejdřív víte, co vám má zůstat.

<p class="pull">Detekce zvuku poslouchá, jak je to hlasité. Rozpoznávání slov poslouchá, co se říká.</p>

## Spustit zvukem, vynechat ticho, nebo spustit slovem

| Způsob | Co nahrávání spustí | Co vám zůstane | Hodí se pro |
|---|---|---|---|
| Detekce zvuku (VOX, VOR) | Zvuk nad nastavenou úrovní | Úsek pro každý hluk | Mluvení ze spaní, chrápání, tichý pokoj |
| Vynechání ticha | Vaše klepnutí na nahrávání | Nahrávka bez tichých úseků | Přednášky, dlouhé poznámky |
| Rozpoznávání slov (TalkSafe) | Slovo, které si zvolíte | Rozhovor od 30 sekund před slovem | Rozhovory, které náhle zvážní |

S nahráváním hovorů a plánovaným nahráváním je to celkem pět druhů; srovnáváme je v [Ne každý „automatický“ diktafon dělá totéž](/blog/cs/auto-recording-types/).

## Mají Samsung a Pixel aktivaci hlasem rovnou v telefonu?

Diktafon od Samsungu nahrává jen tehdy, když ho sami spustíte. Moderátor kanadské komunity Samsungu v únoru 2026 napsal, že aplikace nemá pohotovostní režim, ve kterém by mikrofon čekal na pozadí.

U Záznamníku Google v telefonech Pixel nápověda Google popisuje spuštění klepnutím na nahrávání a o spuštění zvukem se nezmiňuje. K tomu si tedy musíte nainstalovat jinou aplikaci.

## Dvě nastavení, na kterých záleží: hlasitost a ticho

U diktafonu aktivovaného hlasem nastavujete, od jaké hlasitosti se spustí a po jak dlouhém tichu se zastaví. **Voice Activated Recorder** (YHWMob-Lab, přes 100 tisíc stažení) to na Google Play popisuje takto:

- **Hranice:** hodnota od 1 do 100. Můžete ji také nechat na automatice a zvolit jen citlivost: nízkou, střední nebo vysokou.
- **Ticho:** když zvuk zeslábne, aplikace čeká 1 až 40 sekund a pak se zastaví. Při krátkém čase rozdělí soubor i pauza mezi větami.
- **Nejdřív zkouška:** deset sekund mlčte a pak mluvte normálně. Uslyšíte, zda první slovo zůstalo a zda nahrávání nespouštějí už zvuky v místnosti.

Pokud vám nevadí spustit nahrávání ručně a chcete se jen zbavit tichých úseků, hodí se spíš vynechání ticha. Podle popisů na Google Play ho má **Smart Voice Recorder** a také verze Pro aplikace **Easy Voice Recorder**. Dlouhým nahrávkám z výuky se věnujeme v [Jak nahrávat přednášky na telefon: celou hodinu, nebo jen to podstatné](/blog/cs/lecture-recording/), srovnání aplikací najdete v [Nejlepší diktafon pro Android? Sedm aplikací porovnaných podle toho, co nahráváte](/blog/cs/voice-recorder-apps/).

## Mezi lidmi si detekce zvuku skoro neodpočine

Detekce zvuku je silná v tichu a slabá ve společnosti. Zavírající se dveře nebo smích u vedlejšího stolu ji spustí, jakmile překročí hranici. Večer tu máte řadu krátkých souborů a tu jednu větu najdete, jen když si je všechny pustíte.

Sony, které samo diktafony vyrábí, ve své nápovědě píše, že funkci VOR ovlivňují okolní zvuky a že je lepší ji u důležitých nahrávek vypnout. Co po celém dni zanechá diktafon s VOX, popisujeme v [Diktafony se liší tím, kdy začnou nahrávat](/blog/cs/choosing-a-recorder/).

## U rozhovoru začněte slovem, ne hlukem

V rozhovoru nečekáte na něco hlasitého, ale na něco konkrétního. [TalkSafe](/talksafe/cs/) je nahrávací aplikace pro Android a iPhone, která spustí nahrávání po rozpoznání slova, které si zvolíte.

<figure class="shot"><img src="/assets/img/screens/keywords-cs.jpg" alt="Nastavení klíčových slov v TalkSafe. Slova se přidávají tlačítkem mikrofonu a pod ním se zobrazí jejich seznam." width="540" height="960" loading="lazy"><figcaption>Nastavení klíčových slov. Můžete uložit několik slov; stačí, aby bylo rozpoznáno jedno z nich.</figcaption></figure>

- **30 sekund předtím zůstane.** To, co k tomu slovu vedlo, je ve stejném souboru.
- **Čeká na slovo, ne na hlasitost.** Rozpoznávání probíhá přímo v telefonu.
- **Spustí se bez odemykání obrazovky.** Stačí předem zapnout rozpoznávání.
- **Nezáleží na tom, kdo ho řekne.** Můžete zvolit slovo, které nejspíš použije druhá strana, a dvě slova, která často zazní v jedné větě, rozpoznávání výrazně zpřesní.

Na Slovensku si vyžádejte svolení dřív, než rozpoznávání zapnete. Představte si, že vám zítra na konci obyčejného povídání někdo něco slíbí. Při detekci zvuku je ta věta někde mezi zvuky celého dne. Při rozpoznávání slov je ten úsek uložený zvlášť. Rozhovorům u stolu se věnuje [Jak nahrát osobní rozhovor na mobil: domluvené schůzky i rozhovory, které náhle získají na váze](/blog/cs/record-conversation/), srovnání s widgety a hlasovými asistenty je v [Jak začít nahrávat, aniž byste se dotkli telefonu](/blog/cs/hands-free-recording/).

## Smíte nahrát rozhovor, kterého se účastníte?

V Česku upravuje nahrávání hlavně občanský zákoník: bez svolení lze záznam pořídit nebo použít k ochraně vlastních práv, ne však nepřiměřeně. Na Slovensku je potřeba svolení. Co říkají zákony a soudy, popisujeme v [Je legální nahrávat rozhovor bez souhlasu?](/blog/cs/nahravani-rozhovoru/).

## Zvuk na dnešní noc, slovo na zítřek

Jestli vás zajímá, zda mluvíte ze spaní, zapněte si dnes na noc aplikaci s detekcí zvuku a jednou dolaďte hranici. Pokud nechcete přijít o to, co řekne člověk, můžete si také zvolit slovo, které nejspíš zazní. V obou případech už nemusíte hlídat správnou chvíli pro tlačítko.

<p style="font-size:0.8125rem;color:#8A8F9E;margin-top:2rem;">Tento článek slouží k obecné informaci a není právním poradenstvím. Funkce jiných aplikací a zařízení popisujeme podle Google Play, nápovědy Google a Sony a odpovědi v kanadské komunitě Samsungu, stav k prosinci 2026; sami jsme je netestovali. Aplikace pro iPhone spouštěné zvukem nerozebíráme. TalkSafe vyvíjíme my.</p>
