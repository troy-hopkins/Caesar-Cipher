# 🔐 Caesar Cipher

A menu-driven Caesar cipher tool that encrypts, decrypts, and cracks encrypted messages using shift-based letter substitution.

## ✨ Features
- Encrypt 🔒 / Decrypt 🔓 messages with a numeric key
- Crack mode: brute-forces all 25 shifts 🕵️
- Scores each attempt against an English wordlist
- Handles non-alphabetic characters and invalid input

## ⚙️ How It Works
Each letter's position in the alphabet is shifted by the key (wraps around at A/Z). To crack a message, every possible shift is tried and scored against matches in `words_alpha.txt`, with the highest-scoring result returned.

## 🚀 Usage
```bash
python Caesar_Cipher.py
```

## 🐍 Concepts Practised
Lists, string manipulation, loops, dictionaries, file I/O, exception handling, brute-force algorithms

## 📌 Status
Learning project, working and tested. Crack feature requires a `words_alpha.txt` wordlist in the same directory.
