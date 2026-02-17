# 🤖 Inteligentný Telegram Bot s Gemini AI

Vytvorené na základe seminárnej práce, ktorú som napísal, aby som získal známku na univerzite. 

Moderný Telegram bot využívajúci umelú inteligenciu Google Gemini 2.0 Flash na generovanie inteligentných odpovedí v reálnom čase. Bot si pamätá kontext konverzácie a poskytuje personalizované odpovede pre každého používateľa.

## ✨ Vlastnosti

### 🧠 Umelá Inteligencia
- **Gemini 2.0 Flash** - Najnovší AI model od Google pre rýchle a kvalitné odpovede
- **Kontextová pamäť** - Bot si pamätá posledných 5 otázok a odpovede z každej konverzácie
- **Personalizácia** - Každý používateľ má svoju vlastnú izolovanú históriu chatu
- **Inteligentné odpovede** - Stručné, informatívne a priateľské odpovede

### 💬 Funkcie
- `/start` - Úvodná správa s popisom funkcionalít
- `/help` - Detailná nápoveda a kontaktné informácie
- **Automatická odpoveď** - Na každú textovú správu bot odpovedá pomocou AI
- **Thinking indicator** - Používateľ vidí status "Premýšľam..." počas generovania odpovede

### 🔒 Bezpečnosť a Súkromie
- Každý používateľ má samostatnú chat session identifikovanú podľa Telegram ID
- História sa automaticky limituje na 5 posledných správ
- Všetky API kľúče sú uložené v `.env` súbore (nie sú súčasťou kódu)

## 📋 Požiadavky

- **Python 3.7+**
- **Telegram Bot Token** - vytvorený cez [@BotFather](https://t.me/botfather)
- **Google Gemini API kľúč** - z [Google AI Studio](https://aistudio.google.com/app/apikey)

## 🚀 Inštalácia

### Krok 1: Naklonujte repozitár alebo stiahnite súbory
```bash
cd your-project-directory
```

### Krok 2: Vytvorte virtuálne prostredie (odporúčané)
```bash
python -m venv .venv
source .venv/bin/activate  # Na Windows: .venv\Scripts\activate
```

### Krok 3: Nainštalujte závislosti
```bash
pip install -r requirements.txt
```

### Krok 4: Získajte potrebné API kľúče

#### Telegram Bot Token:
1. Otvorte [@BotFather](https://t.me/botfather) v Telegrame
2. Pošlite príkaz `/newbot`
3. Postupujte podľa inštrukcií (názov bota, username)
4. Skopírujte token, ktorý dostanete

#### Gemini API kľúč:
1. Navštívte [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Prihláste sa pomocou Google účtu
3. Kliknite na "Create API Key"
4. Skopírujte vygenerovaný kľúč

### Krok 5: Nakonfigurujte `.env` súbor
Otvorte súbor `.env` a vložte svoje kľúče:
```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```

## ▶️ Spustenie

```bash
python bot.py
```

Ak všetko funguje správne, uvidíte:
```
🤖 Bot je spustený a pripravený na prácu!
```

## 💡 Použitie

### Základné príkazy:

1. **Spustenie bota**
   - Vyhľadajte svojho bota v Telegrame
   - Kliknite na "Start" alebo pošlite `/start`

2. **Získanie nápovedy**
   - Pošlite `/help`

3. **Položenie otázky**
   - Jednoducho napíšte akúkoľvek otázku alebo správu
   - Bot odpovie pomocou AI

### 📝 Príklad dialógu

```
👤 Používateľ: /start

🤖 Bot: 
👋 Ahoj! Som inteligentný Telegram bot s AI technológiou.

🤖 Používam Gemini 2.0 Flash na generovanie odpovedí
💭 Pamätám si posledných 5 otázok a odpovedí z nášho rozhovoru
💬 Jednoducho mi napíš akúkoľvek otázku a pokúsim sa ti pomôcť!

📋 Použite /help pre ďalšie informácie a kontakt

---

👤 Používateľ: Aká je hlavná mesto Slovenska?

🤖 Bot: 🤔 Premýšľam...
🤖 Bot: Hlavné mesto Slovenska je Bratislava. Nachádza sa na 
juhozápade krajiny pri rieke Dunaj a je zároveň najväčším 
mestom Slovenska.

---

👤 Používateľ: Koľko má obyvateľov?

🤖 Bot: 🤔 Premýšľam...
🤖 Bot: Bratislava má približne 440 000 obyvateľov (údaj z roku 2023). 
Je to ekonomické a kultúrne centrum Slovenska.

---

👤 Používateľ: O ktorom meste sme sa práve rozprávali?

🤖 Bot: 🤔 Premýšľam...
🤖 Bot: Rozprávali sme sa o Bratislave, hlavnom meste Slovenska.
Spomínal som, že má približne 440 000 obyvateľov.

---

👤 Používateľ: /help

🤖 Bot:
ℹ️ **Ako funguje tento bot?**

🤖 Používam Gemini 2.0 Flash AI model
💾 Pamätám si posledných 5 správ z našej konverzácie
⚡ Odpovede generujem v reálnom čase

📧 **Kontakt**
Máš otázky alebo návrhy?
Napíš mi na: vielkin1@ucm.sk

Budem rád za tvoje správy!
```

## 🏗️ Štruktúra projektu

```
.
├── bot.py              # Hlavný súbor s kódom bota
├── requirements.txt    # Python závislosti
├── .env               # Konfiguračný súbor s API kľúčmi (nepublikujte!)
└── README.md          # Dokumentácia (tento súbor)
```

## 🔧 Technické detaily

### Ako funguje pamäť konverzácie?

Bot používa **Chat Sessions** z Gemini API:
1. Pri prvej správe od používateľa sa vytvorí nová chat session
2. Všetky následujúce správy sa posielajú do tej istej session
3. Gemini API automaticky udržuje kontext konverzácie
4. Keď počet správ presiahne 10 (5 párov), staršie správy sa odstránia
5. Session je unikátna pre každého používateľa (podľa Telegram ID)

### Prečo Gemini 2.0 Flash?

- **Rýchlosť**: Veľmi rýchle generovanie odpovedí
- **Kvalita**: Presné a prirodzené odpovede
- **Bezplatný tier**: Veľkorysé free kvóty pre testovanie
- **Podpora slovenčiny**: Vynikajúca podpora slovenského jazyka

## 📦 Závislosti

```
python-telegram-bot==20.7  # Telegram Bot API wrapper
python-dotenv==1.0.0       # Načítanie .env súborov
google-generativeai==0.8.3 # Google Gemini API
```

## 🛠️ Riešenie problémov

### Bot nereaguje
- Skontrolujte, či je bot spustený (`python bot.py`)
- Overte, že je TELEGRAM_BOT_TOKEN správny v `.env`
- Skontrolujte pripojenie na internet

### Chyba "API key not found"
- Uistite sa, že je GEMINI_API_KEY správne nastavený v `.env`
- Overte, že API kľúč je aktívny na [Google AI Studio](https://aistudio.google.com/app/apikey)

### Bot neodpovedá inteligentne
- Skontrolujte, či je Gemini API dostupné
- Pozrite konzolu pre chybové hlásenia
- Overte, že máte dostatok kvóty na Gemini API

### ImportError: google.generativeai
```bash
pip install --upgrade google-generativeai
```

## 📧 Kontakt a podpora

Máte otázky, problémy alebo návrhy na vylepšenie?

**Email:** vielkin1@ucm.sk

Budem rád za akúkoľvek spätnú väzbu!

## 📝 Licencia

Tento projekt je voľne dostupný pre osobné aj komerčné použitie.

## 🚀 Možnosti rozšírenia

- 📊 **Analytics** - Sledovanie počtu používateľov a správ
- 🌐 **Multijazyčnosť** - Automatická detekcia jazyka
- 💾 **Perzistentná pamäť** - Ukladanie histórie do databázy
- 🖼️ **Podpora obrázkov** - Generovanie odpovedí na základe obrázkov
- ⚙️ **Nastavenia používateľa** - Prispôsobenie štýlu odpovedí
- 🔔 **Notifikácie** - Proaktívne správy používateľom

---

Vytvorené s ❤️ pomocou Python, Telegram Bot API a Google Gemini AI
