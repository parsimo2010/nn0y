---
title: "Projects"
permalink: /projects/
classes: wide
excerpt: "NN0Y radio builds and software experiments, with OscarSDR's build logs in order."
---

These are the radio and software projects I’m working on. Start with the first OscarSDR log or jump straight to the build or code that interests you.

## Radio builds

<div class="nn-bench-grid">
  <section class="nn-bench-panel" aria-labelledby="oscarsdr">
    <p class="nn-status">In progress</p>
    <h3 id="oscarsdr">OscarSDR</h3>
    <p>Can I build a software-defined radio from readily available parts and get it to cover the 2 m band? The first three logs go from the draft schematic to oscillator troubleshooting and bench tests of the mixer.</p>
    <nav aria-label="OscarSDR build logs">
      {% include nn0y-series-links.html series="OscarSDR" %}
    </nav>
  </section>
  <section class="nn-bench-panel" aria-labelledby="receiver-prototype">
    <p class="nn-status">In progress</p>
    <h3 id="receiver-prototype">Receiver Prototype (Rx v0)</h3>
    <p>A separate Tayloe-detector receiver on a PCB I milled at home. An ESP32-S3 tunes the oscillator and GNU Radio processes the audio. The first bench test picked up my own signal from a nearby dummy load. The log shows the schematic, board, and what needed rework.</p>
    <p><a href="{% post_url 2025-02-10-receiver-prototype %}">Read the receiver build log</a></p>
  </section>
</div>

## Decoding and digital modes

<div class="nn-bench-grid">
  <section class="nn-bench-panel" aria-labelledby="morsedecode">
    <p class="nn-status">In progress</p>
    <h3 id="morsedecode">MorseDecode</h3>
    <p>A real-time CW audio decoder for the browser and terminal. It follows drifting tones, uses phase and timing evidence to recover weak marks in fades, and searches for the best fit across whole sequences of dits and dahs.</p>
    <ul>
      <li><a href="https://parsimo2010.github.io/MorseDecode/">Try MorseDecode in the browser</a></li>
      <li><a href="https://github.com/parsimo2010/MorseDecode">MorseDecode source and benchmarks</a></li>
    </ul>
  </section>
  <section class="nn-bench-panel" aria-labelledby="ht-digimodes">
    <p class="nn-status">In progress</p>
    <h3 id="ht-digimodes">HT-DigiModes</h3>
    <p>Experimental digital voice firmware for handheld radios. Standalone M17 voice on the Baofeng DM-1701 has made an on-air contact. Host-assisted RADE BBFM is a separate research track.</p>
    <p><a href="https://github.com/parsimo2010/HT-DigiModes">HT-DigiModes firmware and test notes</a></p>
  </section>
  <section class="nn-bench-panel" aria-labelledby="xteink-ft8">
    <p class="nn-status">In progress</p>
    <h3 id="xteink-ft8">xteink-ft8</h3>
    <p>A pocket e-ink controller for field FT8. An Xteink X4 Pro talks to WSJT-X through a Raspberry Pi over local Wi-Fi. The UI runs on the reader, and end-to-end transmit testing is still underway.</p>
    <p><a href="https://github.com/parsimo2010/xteink-ft8">xteink-ft8 source and setup notes</a></p>
  </section>
</div>
