---
title: "Tools & Resources"
permalink: /tools/
excerpt: "CW practice sites, RF bench references, radio software, band conditions, and a calculator for SWR and mismatch loss."
---

A short list for practicing CW, checking something on the bench, or deciding what band to try.

## CW practice

- [VBand](https://hamradio.solutions/vband/) and [Vail](https://vail.woozle.org/) let you send CW with other operators over the internet without tying up a radio.
- [HamRadioDuo](https://www.youtube.com/@HamRadioDuo) covers learning CW. Its [CW chatbot](https://cw-bot.hamradioduo.com/) gives you someone to send to when you want to practice on your own.
- [My RP2040 paddle adapter]({% post_url 2025-04-10-continuing %}) shows how I used a spare board to connect a real paddle to Vail.

## RF bench and measurements

- [My toroid measurements]({% post_url 2025-05-03-toroids %}) compare inductance and Q for four cores on a NanoVNA. The [NanoVNA project](https://nanovna.com/) is a starting point for instrument documentation.
- [Toroids.info](https://toroids.info/) estimates inductance from the core and turn count. [Kits and Parts](https://www.kitsandparts.com/) is where I ordered the Micrometals cores used in that comparison.
- [SWR and mismatch loss](#swr-calculator) puts a standing-wave ratio in terms of reflected power and dB.

## Radio software

- [MorseDecode](https://parsimo2010.github.io/MorseDecode/) listens to CW audio and decodes it in the browser. See [Projects]({{ '/projects/#morsedecode' | relative_url }}) for source and benchmarks.
- [WSJT-X](https://wsjt.sourceforge.io/wsjtx.html) runs FT8 and other weak-signal modes. My [FT8 and logging notes]({% post_url 2025-03-28-awards %}) cover what I did with the ADIF log afterward.

## Band conditions

- [HamQSL solar data](https://www.hamqsl.com/solar.html) is the source of the band-condition and maximum usable frequency displays on the NN0Y home page.
- [Reverse Beacon Network](https://www.reversebeacon.net/) shows which CW stations the skimmers are hearing. Check recent spots on a band to see which paths are open.

## SWR and mismatch loss
{: #swr-calculator}

{% include nn0y-swr-calculator.html %}
