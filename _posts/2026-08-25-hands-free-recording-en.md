---
lang: en
ref: hands-free-recording
categories: en
permalink: /blog/en/hands-free-recording/
date: 2026-08-25
last_modified_at: 2026-12-27
eyebrow: How to
title: "How to start recording without touching your phone"
description: "Four ways to begin a recording hands-free on Android, what each one actually requires, and which ones keep working with the screen locked and the phone in your pocket."
app: true
app_description: "A voice recorder for Android and iPhone that starts recording automatically when it hears a word you set in advance. When recording begins, the 30 seconds preceding it are saved with the file."
faq:
  - q: "Is there an app that starts recording when it hears a specific word?"
    a: "Yes. TalkSafe is a voice recorder for Android and iPhone that begins recording when it hears a word the user has set in advance, without unlocking the phone or opening the app. It also saves the 30 seconds of audio that preceded the trigger."
  - q: "Can a phone start recording while the screen is locked?"
    a: "Yes, if the app runs as a foreground service with a persistent notification. TalkSafe works this way: the listening runs in the background and recording starts on the keyword even when the screen is off and the phone is in a pocket or bag."
  - q: "Can I record audio from before I pressed record?"
    a: "Only with an app that keeps a rolling buffer. TalkSafe saves the 30 seconds preceding the moment recording started, so the sentence that made you decide to record is included in the file rather than lost just before it."
  - q: "Do voice assistants work for this?"
    a: "Not well. Siri, Google Assistant and Bixby are built to recognise their owner's voice and respond audibly, which interrupts the conversation and tells the other person what you are doing. A keyword recorder detects the word itself regardless of who spoke it and starts silently."
  - q: "Does the keyword have to be something I say?"
    a: "No, and this is the part most people miss. Because detection is not tied to a specific speaker, you can set words the other person is likely to say. In situations where you cannot speak freely, that is the only setting that works."
  - q: "Does hands-free recording drain the battery?"
    a: "Continuous listening costs more than an idle phone but far less than continuous recording, because recognition runs on the device and only short audio is retained until a keyword matches."
---

There is a specific moment this question comes from. A conversation turns, and you realise you should be recording — but reaching for your phone at that exact moment is either impossible or obviously rude.

So: what actually starts a recording without your hands?

<p class="pull">Four methods exist on Android. Only one of them works with the phone in your pocket and the screen off.</p>

## The four options

| Method | Starts on | Works with screen locked | Keeps audio from before |
| --- | --- | --- | --- |
| Widget or shortcut | A tap | On Galaxy, with a lock screen widget (wake the screen and tap) | No |
| Scheduled recording | A set time | Yes | No |
| Voice assistant command | Your voice, spoken to it | Yes, but it responds out loud | No |
| Keyword-triggered recorder | Any spoken keyword | Yes, silently | Yes, with a rolling buffer |

The differences matter more than the table suggests, so here is what each one really means.

## Widgets and shortcuts

A home-screen widget removes two steps — you no longer open the app and press record inside it. But you still have to wake the screen and tap.

Useful when you have a second and a free hand. Useless in the situation that produced the question.

On a Galaxy, a Voice Recorder widget can also sit on the lock screen, and you can tap that one without unlocking. How to add it is in [How to start recording from the lock screen on Android (Galaxy and Pixel)](/blog/en/record-from-lock-screen/).

## Scheduled recording

Some recorders let you set a start time in advance. If you know a meeting begins at 14:00, this works, and it is fully hands-free.

The limitation is obvious: you have to know when. Most of the moments people want recorded are not scheduled.

## Voice assistants

Siri, Google Assistant and Bixby can start a recording on command, and they work with the screen locked.

Three problems, though.

**They answer out loud.** The conversation stops and the other person knows exactly what just happened.

**They are tied to your voice.** Assistants are built to recognise their owner. If you cannot speak — which is common in exactly these situations — there is no trigger.

**They start from zero.** Whatever was said before the command is gone.

## Keyword-triggered recording

This is the category built for the problem. The app listens for words you chose in advance and starts recording when it hears one.

[TalkSafe](/talksafe/en/) is an app for Android and iPhone that works this way. Word recognition runs on the device, recording begins **with the screen locked and the phone in a pocket**, and there is no sound or visible change at the moment it starts.

<figure class="shot"><img src="/assets/img/screens/active-en.jpg" alt="TalkSafe screen showing keyword detection active, with a Stop button." width="540" height="960" loading="lazy"><figcaption>Keyword detection active. It keeps listening in the background with the screen off or the app closed.</figcaption></figure>

Two properties make this different from the other three.

**The keyword is not tied to your voice.** Detection is of the word itself, regardless of who said it. So you can set what the *other* person is likely to say — a landlord's *deposit*, a dealer's *warranty*, a manager's *contract*. The moment the subject comes up is the moment recording starts, and you did nothing.

**The 30 seconds before are kept.** TalkSafe saves the half-minute preceding the trigger. This solves the problem that ruins every button-based recorder: you usually realise a sentence mattered a beat *after* it was said. With a rolling buffer, that sentence is at the front of the file instead of just outside it.

## What to set as a keyword

There is no universal list, and anyone offering one is guessing. Two rules hold everywhere.

**Few, not many.** Twenty common words will start recordings over lunch. Two or three that belong to a specific situation will not.

**Specific, not generic.** *Problem* appears in any conversation. *Deposit* does not.

A practical trick: set two words likely to appear in the same sentence, so either one triggers it.

## What this app does not do

A notification stays visible for the entire recording and **cannot be switched off**. There is no hidden mode and no disguised icon.

TalkSafe assumes you are recording a conversation you take part in. Whether that is lawful depends on where you are. In the **US**, federal law lets a participant record, but about a dozen states require everyone's consent — [the state-by-state breakdown](/blog/en/state-recording-consent/) works through which. In **Canada**, the Criminal Code lets a party to a private communication record it. In the **UK**, recording a conversation you take part in for your own records is generally not a criminal offence. In **Australia** it depends on the state: Victoria lets a party record (Surveillance Devices Act 1999, s 6), while New South Wales requires everyone's consent unless an exception applies, such as protecting the recorder's lawful interests (Surveillance Devices Act 2007, s 7). In **Europe** the split is sharp: the **Netherlands** (Criminal Code arts. 139a and 139c), **Belgium** (Court of Cassation, 2015) and **Sweden** (Criminal Code ch. 4 s. 9a) let a participant record, while **Germany** (§ 201 StGB), **France** (Penal Code art. 226-1) and **Switzerland** (art. 179ter) make it an offence without consent, even for a participant. Ireland, Norway, Denmark and Finland are not covered here.

Where everyone's consent is needed, the keyword can collect it: with `record` as the word, recording starts the moment you ask "Mind if I record this?", and the answer is in the file. The sequence is set out in [In an all-party state, ask — and let the answer land in the file](/blog/en/recording-with-consent/).

## The short version

If you need a recording to start while your phone is in your pocket and you cannot speak or reach for it, a keyword-triggered recorder is the only one of the four that does it. If you also need what was said just before, the rolling buffer is the part to look for.

A police stop is one of the clearest cases where your hands are not free. See [can you record the police?](https://hcompany-kr.github.io/blog/en/recording-police/)

How sound-activated recorder apps work, and which settings to adjust, is covered in [Voice-activated recording on Android: how it works, and when a word beats sound](/blog/en/voice-activated-recorder/).

Where the built-in recorder is on each phone, and how to start it, is in [How to record audio on an Android phone: finding the voice recorder on Samsung, Pixel and Motorola](/blog/en/record-audio-android/).
