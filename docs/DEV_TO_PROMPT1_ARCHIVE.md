---
title: "ArcanumFleet 2026 Ship's Log: An Interactive Year-in-Review Archive with Solana Time-Capsule Attestation & Gemini Reflection"
published: true
tags: devchallenge, newyearchallenge, solana, ai
---

*This is a submission for the [DEV New Year Challenge: Build Your 2026 Archive](https://dev.to/challenges/new-year-2026-12-30)*

## What I Built

**ArcanumFleet 2026 Ship's Log** is an interactive personal archive of everything I built and shipped in 2026 — from a 5-for-5 sweep of the CoinGecko × Superteam Solana Long-Tail Hackathon (including a native Android Seeker APK) and a zero-dependency x402 validator, to an NVIDIA OpenShell sandbox, a Sentry-traced open-weight AI agent, a hands-free Presage SmartSpectra game, a fail-closed Nym Mixnet BNB agent, and a live Bittensor Testnet subnet (`NetUID 827`).

I wanted an archive that feels like a real ship's log: filterable by ecosystem (**Solana**, **AI & Agents**, **Privacy & Infra**), cryptographically sealable on **Solana**, and reflective via **Google AI (Gemini 2.5 Flash)**.

## Demo

- **Live Deployed Archive:** https://arcanumfleet.tech/archive-2026.html
- **Full Live Portfolio:** https://arcanumfleet.tech/overview

## Code

https://github.com/LarynaB/arcanumfleet-2026-archive

## How I Built It

- **Frontend (`index.html` / `archive-2026.html`):** Zero-framework static HTML/CSS/JS hosted live on `arcanumfleet.tech` so it loads instantaneously and stays readable years from now.
- **Best Use of Solana:** Uses WebCrypto (`crypto.subtle.digest("SHA-256")`) in the browser — mirrored by our unit-tested Python module `archive_digest.py` — to compute a deterministic SHA-256 digest of the canonical 2026 Ship's Log JSON and format a verifiable **Solana Memo Program** (`MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr`) payload (`arcanumfleet:2026-archive:<sha256>`, strictly under Solana's 566-byte memo limit).
- **Best Use of Google AI:** Integrates **Gemini 2.5 Flash** (`generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent`) directly in the browser (BYO Google AI Studio key, never stored) to synthesize the 2026 milestone log into concise 2027 trajectory insights, with a clean offline fallback.

## Prize Categories

Entering **both**:
- **Best Use of Solana:** Cryptographic SHA-256 time-capsule attestation formatted for the Solana Memo Program, plus 2026 Solana builds highlighted throughout the archive.
- **Best Use of Google AI:** Live Gemini 2.5 Flash reflection synthesizer turning the 2026 archive into actionable 2027 goals.
