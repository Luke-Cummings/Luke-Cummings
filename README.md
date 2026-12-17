<!-- Made by tools/build.py from projects.json. To change this page, edit projects.json and run: python tools/build.py -->

<img src="assets/banner.svg" alt="Luke Cummings. High school junior, future computer engineer. I build small, working apps and test them as I go." width="100%">

**Website: [luke-cummings.github.io](https://luke-cummings.github.io/)**

## Projects

<a href="https://github.com/Luke-Cummings/shift-swap">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/shift-swap-dark.svg">
  <img src="assets/shift-swap-light.svg" alt="Shift Swap: A shift-trading app for hourly workers. 27 database tests. 36 browser checks. Row-level security." width="100%">
</picture>
</a>

Coworkers post a shift they can't work, someone picks it up, and the manager approves it, all from a phone. The rules (who can see a shift, who can approve it, what happens when two people grab the same shift at once) are enforced in PostgreSQL with row-level security, so a modified client can't bypass them.

**[Try the live app](https://luke-cummings.github.io/shift-swap/)** &nbsp;|&nbsp; [Read the code](https://github.com/Luke-Cummings/shift-swap) &nbsp;|&nbsp; JavaScript, PostgreSQL, Supabase, Playwright, GitHub Actions

<br>

<a href="https://github.com/Luke-Cummings/missed-call-bot">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/missed-call-bot-dark.svg">
  <img src="assets/missed-call-bot-light.svg" alt="Missed-Call Bot: Texts back customers when a business misses their call. 9 tests on Node 20, 22, 24. Checks Twilio signatures. Voicemail alerts." width="100%">
</picture>
</a>

A Node.js webhook service for local businesses, written as serverless functions for Vercel (not deployed yet). When nobody answers, it texts the caller a booking link, alerts the owner, and records a voicemail. It rejects any request that isn't signed by Twilio, and it keeps working when texting fails.

[Read the code](https://github.com/Luke-Cummings/missed-call-bot) &nbsp;|&nbsp; Node.js, Twilio, Vercel, GitHub Actions

<br>

<sub>Tests run in GitHub Actions on Node 20, 22 and 24. Shift Swap also has 36 Playwright browser checks that I run locally.</sub>

## Right now

- **Learning:** Harvard CS50x (C, Python, SQL), on my own
- **Next:** C++, then my first CUDA programs on my RTX 4060
- **Goal:** an AI inference engine in C++ and CUDA
- **How I learn:** I build with AI pair-programming, then work through every line until I can explain it.

<!-- Add your LinkedIn: put the link in projects.json under "linkedin", then run python tools/build.py -->
