# GharBaat — Call Family More 🏠

**Speak in your language. Family hears it in theirs — and can reply back.**

Millions of people work far from home and call family who speak a different
language — a son in Delhi speaking Hindi, a mother in Madurai speaking Tamil.
GharBaat is a one-screen voice-message bridge for them: record a short voice
note in your language, and your family hears it spoken aloud in theirs.
One tap swaps direction, so they can reply the same way.

Built for the **Sarvam Year-End Hackathon** (track: *Call Family More*).

## How it works — 3 Sarvam products, one flow

| Step | Sarvam product | What it does here |
|---|---|---|
| 1. Listen | **Saaras** (`saaras:v3`, speech-to-text) | Transcribes the recorded voice note |
| 2. Translate | **Mayura** (`mayura:v1`, translate) | Translates between 11 Indian languages + English |
| 3. Speak | **Bulbul** (`bulbul:v3`, text-to-speech) | Speaks the message aloud in the family's language |

Languages: Hindi, English, Bengali, Tamil, Telugu, Kannada, Malayalam,
Marathi, Gujarati, Punjabi, Odia. Typing works too, for quiet rooms.

## Run it

```bash
export SARVAM_API_KEY=<your key from dashboard.sarvam.ai>
python3 server.py
# open http://localhost:8000
```

No dependencies — Python 3 standard library only. The key stays on the
server; the browser only talks to the three local `/api/*` routes, which
proxy to `api.sarvam.ai`.

## Verified end-to-end (24–25 Dec 2026)

- Bulbul TTS: Hindi sample voice generated (HTTP 200)
- Saaras STT: that audio transcribed back word-for-word (HTTP 200)
- Mayura translate: Hindi → English "Hello mom, I am good." (HTTP 200)
- 25 Dec full round trip with AI sample voices: son speaks Hindi →
  Saaras transcribes → Mayura translates Hindi → Tamil → Bulbul speaks
  Tamil for mother; mother replies in Tamil → translated back to Hindi
  voice. All 8 API calls HTTP 200.

## What's next

- Shareable family link (one link per family, no login for parents)
- Saved voice-note thread with replay
- WhatsApp delivery of the translated voice note
