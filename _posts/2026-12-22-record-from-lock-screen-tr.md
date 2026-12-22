---
lang: tr
ref: record-from-lock-screen
categories: tr
permalink: /blog/tr/record-from-lock-screen/
date: 2026-12-22
eyebrow: Rehber
title: "Android'de kilit ekranından ses kaydı nasıl başlatılır (Galaxy ve Pixel)"
description: "Galaxy'de kilit ekranına eklenen Ses Kaydedici widget'ı, telefonun kilidini açmadan kaydı başlatır. One UI 7'den itibaren widget, kilit ekranına basılı tutularak eklenir; saate dokunma yöntemi artık yok. Pixel'in kilit ekranı kısayollarında Kaydedici yok, Hızlı Ayarlar'da bir kutucuk var. TalkSafe, belirlediğiniz kelime algılandığında dokunmadan başlar ve önceki 30 saniyeyi de saklar."
image: /assets/img/og/record-from-lock-screen-tr.png
image_alt: "Android kilit ekranından kayıt başlatmanın yolları. Galaxy: Ses Kaydedici widget'ına dokunun. Pixel: Hızlı Ayarlar'daki Kaydedici kutucuğuna dokunun. TalkSafe: belirlenen kelime algılandığında başlar ve önceki 30 saniyeyi saklar."
app: true
app_description: "Önceden belirlediğiniz bir kelimeyi duyduğunda kayda otomatik olarak başlayan Android ve iPhone için bir ses kayıt uygulaması. Kayıt başladığında önceki 30 saniyeyi de saklar."
faq:
  - q: "Android'de kilit ekranından ses kaydı nasıl başlatılır?"
    a: "Samsung Galaxy'de kilit ekranına basılı tutun, Widget ekle'ye dokunun ve Ses Kaydedici'yi seçin; sonra telefonun kilidini açmadan widget'a dokunarak kaydı başlatabilirsiniz. Pixel'de Hızlı Ayarlar'a Kaydedici kutucuğu ekleyebilirsiniz. Hiçbir şeye dokunmadan başlatmak için TalkSafe gibi, belirlediğiniz bir kelime algılandığında başlayan bir kayıt uygulaması kullanabilirsiniz."
  - q: "One UI 7'den sonra Galaxy kilit ekranındaki ses kaydedici nereye gitti?"
    a: "One UI 7, saate dokununca çıkan FaceWidget'ı kaldırdı. Samsung'un Ses Kaydedici ekibi, kilit ekranına basılı tutup düzenleme ekranını açmayı, saatin hemen altındaki Widget ekle'ye dokunmayı ve Ses Kaydedici widget'ını seçmeyi öneriyor."
  - q: "Pixel kilit ekranından ses kaydedebilir mi?"
    a: "Google, Pixel kilit ekranı kısayolları olarak Rahatsız Etmeyin, Home, QR kod tarayıcı, Cüzdan, Kamera, El feneri, Sesi kapat ve Video kamerayı sayıyor; Kaydedici listede yok. Hızlı Ayarlar'a Kaydedici kutucuğu eklenebiliyor, ancak telefon kilitliyken kaydı başlatıp başlatmadığı Google yardımında yazmıyor."
  - q: "Ekran kilitliyken veya kapalıyken Android ses kaydına devam eder mi?"
    a: "Çoğunlukla evet. Pixel'in Kaydedici uygulaması ekran kapanınca kayda devam eder, Samsung Ses Kaydedici de arka planda kaydı destekler. Galaxy ekran kilitlenince kaydı durduruyorsa Ayarlar > Uygulamalar > Ses Kaydedici > Pil bölümünde pil kullanımını Kısıtlanmamış yapın."
  - q: "Ses Kaydedici widget'ı Galaxy kilit ekranımda neden görünmüyor?"
    a: "Samsung'un Ses Kaydedici ekibi, uygulamanın bildirim iznini açmayı, Ses Kaydedici'yi derin uykudaki uygulamalar listesinden çıkarmayı, uygulamayı bir kez açmayı ve telefonu yeniden başlatmayı öneriyor."
  - q: "Telefonun kilidini açmadan ve düğmeye basmadan kayda başlayan bir uygulama var mı?"
    a: "TalkSafe, belirlediğiniz bir kelime algılandığında ekran kilidini açmadan kaydı başlatan ve başlamadan önceki 30 saniyeyi de saklayan bir Android ve iPhone ses kayıt uygulamasıdır."
---

Konuşma birden önemli bir yere geliyor. Telefon cebinizde. Çıkarıyorsunuz, kilidini açıyorsunuz, kayıt uygulamasını arıyorsunuz, düğmeye basıyorsunuz; o sırada saklamak istediğiniz cümle çoktan bitmiş oluyor.

Yavaş olduğunuzdan değil. Kilitli bir telefondan çalışan bir kayda geçmek zaten birkaç adım sürüyor. Bu adımları Galaxy'de, Pixel'de ve dokunmak yerine bir kelimeyle başlatarak nasıl azaltabileceğinizi sırayla anlattık. Konumuz ses kaydı, ekranın videosunu çekmek değil.

<p class="pull">Kilit ekranı widget'ı kilit açma adımını ortadan kaldırır. Telefonu çıkarmak, dokunmak ve dokunmadan önce söylenenler olduğu gibi kalır.</p>

## Kilit ekranından kayıt başlatmanın üç yolu

| Yöntem | Kilit açma | Elinizle yaptığınız | Kayda giren bölüm |
|---|---|---|---|
| Galaxy kilit ekranı widget'ı | Gerekmez | Ekranı uyandırıp widget'a dokunmak | Dokunduğunuz andan itibaren |
| Pixel Hızlı Ayarlar kutucuğu | Google yardımında belirtilmiyor | Ekranı uyandırıp aşağı kaydırmak ve dokunmak | Dokunduğunuz andan itibaren |
| TalkSafe kelime algılama | Gerekmez | Algılama açıksa hiçbir şey | Kelime algılanmadan 30 saniye öncesinden itibaren |

Yazının yazıldığı tarihte (Aralık 2026) Samsung ve Google'ın resmi yardımına ve Samsung Community'deki Ses Kaydedici ekibinin yanıtlarına dayanır.

## Galaxy: kilit ekranına Ses Kaydedici widget'ı ekleyin

**One UI 7 ve sonrasında** kilit ekranında boş bir alana basılı tutarak düzenleme ekranını açın. Saatin hemen altındaki **Widget ekle**'ye dokunun, **Ses Kaydedici** altından bir widget seçin ve **Bitti**'ye dokunun. Bundan sonra ekranı uyandırıp widget'a dokunmanız yeterli.

Eskiden saate dokununca kayıt düğmesi çıkardı. One UI 7 bu FaceWidget'ı kaldırdı; güncellemeden sonra düğmeyi bulamadıysanız yanlış bir şey yapmıyordunuz.

**One UI 7'den önceki sürümlerde** Samsung'un rehberi Ses Kaydedici'yi **Ayarlar > Kilit ekranı ve AOD > Widget'lar** bölümünden açmayı söylüyor. Ardından ekranı uyandırmak için iki kez dokunun, saate dokunun ve kaydedici simgesine dokunun.

## Widget görünmüyorsa veya kaydı başlatmıyorsa

Samsung'un Ses Kaydedici ekibi dört şeyi denemeyi öneriyor: uygulamanın bildirim iznini açmak, onu derin uykudaki uygulamalardan çıkarmak, uygulamayı bir kez açmak ve telefonu yeniden başlatmak.

ABD Samsung Community'de 2026'da bir Galaxy S24 kullanıcısı, One UI 8.5 güncellemesinden sonra widget'ın kaydı başlatmadığını yazdı; bir başkası da aynı sorunu yaşadığını söyledi. Samsung'un nedenine dair bir açıklamasını bulamadık. Önemli bir görüşmeden önce widget'a bir kez dokunmak şüpheyi ortadan kaldırır.

## Pixel: kilit ekranı kısayollarında Kaydedici yok

Google; Rahatsız Etmeyin, Home, QR kod tarayıcı, Cüzdan, Kamera, El feneri, Sesi kapat ve Video kamerayı sayıyor. Bunun yerine **Hızlı Ayarlar**'a Kaydedici kutucuğu ekleyebilirsiniz: iki kez aşağı kaydırın, kalem simgesine dokunun ve Kaydedici kutucuğunu yukarı sürükleyin (Android Central, 2022).

Bu kutucuğun telefon kilitliyken kaydı başlatıp başlatmadığı Google yardımında yazmıyor; biz de denemedik.

## Başlayan kayıt, ekran kilitlenince genellikle sürer

Pixel'in Kaydedici uygulaması ekran kapanınca kayda devam eder, Samsung Ses Kaydedici de arka planda kaydı destekler. TalkSafe'teki manuel kayıt da ekranı kilitledikten sonra sürer. Galaxy kilitlenince duruyorsa **Ayarlar > Uygulamalar > Ses Kaydedici > Pil** bölümünde pil kullanımını Kısıtlanmamış yapın. Tek bir kaydın kaç saat sürebileceği [Android'de tek seferde kaç saat ses kaydı yapılır? Uygulamaya göre kayıt süresi sınırı](/blog/tr/recording-time-limit/) yazısında.

iPhone'un kendi uygulamalarını ve Motorola ile Xiaomi kilit ekranlarını bu yazıda ele almadık. Kaydedicinin hangi telefonda nerede olduğu [Android telefonda ses kaydı nasıl yapılır: Samsung, Pixel ve Motorola'da ses kaydedici nerede](/blog/tr/record-audio-android/) yazısında.

## Telefonu çıkaracak an yoksa kaydı bir kelime başlatabilir

Telefon zaten elinizdeyse en hızlısı widget'tır. Ama gerçekten önemli olduğunda karşınızdaki kişi genellikle tam önünüzdedir. Cümlenin ortasında telefonu çıkarıp ekranı açmak sanıldığından daha rahatsız edicidir ve siz tereddüt ederken sözler geçip gider.

[TalkSafe](/talksafe/tr/), belirlediğiniz bir kelime algılandığında kaydı başlatan bir Android ve iPhone ses kayıt uygulamasıdır.

<figure class="shot"><img src="/assets/img/screens/active-tr.jpg" alt="Anahtar kelime algılamasının etkin olduğu TalkSafe ekranı ve Durdur düğmesi." width="540" height="960" loading="lazy"><figcaption>Anahtar kelime algılama etkin. Ekran kapalıyken ya da uygulama kapatılmışken arka planda dinlemeye devam eder.</figcaption></figure>

- **Ekran kilidini açmadan başlar.** Algılamayı önceden açtıysanız telefonu çıkarmanız veya bir yere dokunmanız gerekmez.
- **Önceki 30 saniye de kalır.** Widget dokunduğunuz andan itibaren kaydeder; TalkSafe kaydı ise başlamadan önceki 30 saniyeyi içerir.
- **Karşı tarafın söyleyeceği bir kelime olabilir.** Anahtar kelimeler konuşan kişiye bağlı değildir, kim söylerse söylesin algılanır.
- **Yalnızca gereken bölümü tutabilirsiniz.** [Kesme](/blog/tr/trim-recording/) orijinali korur ve kesilen bölümü yeni dosya olarak kaydeder.

Türkiye'de katıldığınız bir konuşmayı rıza olmadan kaydetmek TCK 133/2'ye göre suçtur; ayrıntılar [Gizli ses kaydı almak suç mu?](/blog/tr/ses-kaydi-suc-mu/) yazısında.

Sesli asistanları ve zamanlanmış kaydı da içeren karşılaştırma [Telefona dokunmadan kayda nasıl başlanır](/blog/tr/hands-free-recording/) yazısında.

## Bugün yapmaya değer tek şey

Galaxy kullanıyorsanız şimdi kilit ekranına basılı tutun, widget'ı ekleyin ve bir kez dokunun. Bir dakika sürer, bir dahaki sefere aramazsınız. Önemli sözler daha çok telefonu çıkarmanın zor olduğu anlarda söyleniyorsa, TalkSafe'te bir kelime belirleyip algılamayı açık bırakmak da bir yoldur. O zaman hiçbir şeye dokunamamış olsanız bile önceki 30 saniye oradadır.

<p style="font-size:0.8125rem;color:#8A8F9E;margin-top:2rem;">Menüler ve özellikler, yazının yazıldığı tarihteki Samsung ve Google resmi yardımına, Samsung Community'ye ve Android Central'a dayanır; modele ve yazılım sürümüne göre değişebilir. TalkSafe'i biz geliştiriyoruz.</p>
