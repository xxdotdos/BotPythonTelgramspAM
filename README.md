# 🚀 Lokketo Telegram Spam Bot

Bot automatico per inviare messaggi promozionali nei gruppi Telegram ogni 10 minuti.

## 📋 Prerequisiti

- Python 3.8 o superiore
- Account Telegram
- API ID e API Hash (già ottenuti da https://my.telegram.org)

## 🔧 Installazione

### 1. Installa Python
Se non hai Python installato, scaricalo da: https://www.python.org/downloads/

Durante l'installazione, **assicurati di selezionare "Add Python to PATH"**!

### 2. Installa le dipendenze

Apri il terminale/PowerShell nella cartella del bot e esegui:

```bash
pip install -r requirements.txt
```

### 3. Configura il file .env

Apri il file `.env` e modifica **SOLO** questa riga:

```env
PHONE_NUMBER=+39YOUR_PHONE_NUMBER
```

Sostituisci `+39YOUR_PHONE_NUMBER` con il tuo numero di telefono completo di prefisso internazionale.

**Esempio:**
- Se il tuo numero è 333 1234567, scrivi: `PHONE_NUMBER=+393331234567`

**⚠️ IMPORTANTE:** Le altre credenziali (API_ID e API_HASH) sono già configurate!

## 🚀 Avvio del Bot

### Windows
Doppio click su `spam_bot.py` oppure esegui nel terminale:

```bash
python spam_bot.py
```

### Primo Avvio

Al primo avvio, Telegram ti chiederà:

1. **Codice di verifica**: Controlla i messaggi di Telegram e inserisci il codice
2. **Password 2FA** (se abilitata): Inserisci la tua password di Telegram

Dopo il primo accesso, il bot salverà la sessione e non ti chiederà più le credenziali.

## 📊 Funzionamento

Il bot:

1. ✅ Si connette al tuo account Telegram
2. 🔍 Trova automaticamente tutti i gruppi nelle cartelle "Spam" e "SPAM1"
3. 📤 Invia il messaggio promozionale a tutti i gruppi
4. ⏰ Aspetta 10 minuti
5. 🔄 Ripete dal punto 3

### Output del Bot

```
🚀 Starting Lokketo Spam Bot...
📱 Connecting to Telegram...
✅ Connected successfully!

🔍 Searching for groups in folders: Spam, SPAM1
   ✓ Found: Italian spam (in Spam)
   ✓ Found: SpamAll (in SPAM1)
   ...

✅ Found 103 groups to spam
⏰ Will send messages every 10 minutes

============================================================
🔄 CYCLE #1 - 15:30:45
============================================================

[1/103] Sending to: Italian spam
   ✅ Sent successfully!
   ⏳ Waiting 3.2s before next message...
[2/103] Sending to: SpamAll
   ✅ Sent successfully!
   ...
```

## ⚙️ Personalizzazione

### Cambiare l'intervallo di tempo

Nel file `.env`, modifica:

```env
INTERVAL_MINUTES=10
```

Puoi impostare qualsiasi valore (es: 5, 15, 30 minuti)

### Cambiare il messaggio

Nel file `.env`, modifica la sezione `MESSAGE=...` con il tuo testo.

## 🛑 Fermare il Bot

Premi `Ctrl+C` nel terminale per fermare il bot in modo sicuro.

## ⚠️ Note Importanti

### Rate Limiting

Telegram ha limiti anti-spam. Il bot:
- Aggiunge delay casuali (2-5 secondi) tra i messaggi
- Gestisce automaticamente i FloodWait errors
- Se vieni limitato, il bot aspetterà il tempo richiesto

### Sicurezza Account

- ✅ Usa il bot SOLO in gruppi che permettono spam
- ✅ Non esagerare con la frequenza (10 minuti è sicuro)
- ⚠️ Troppo spam può causare ban temporanei

### Risoluzione Problemi

**"No groups found in target folders"**
- Assicurati che i tuoi gruppi siano nelle cartelle "Spam" o "SPAM1"
- Verifica i nomi delle cartelle (case-sensitive)

**"FloodWait" errors**
- Normale se invii molti messaggi
- Il bot aspetterà automaticamente

**"ChatWriteForbiddenError"**
- Non hai permessi di scrittura in quel gruppo
- Il bot salterà quel gruppo e continuerà

## 📁 Struttura File

```
Spammer Bot/
├── spam_bot.py          # Script principale
├── requirements.txt     # Dipendenze Python
├── .env                 # Configurazione (SENSIBILE!)
├── .gitignore          # File da ignorare in Git
├── README.md           # Questa guida
└── lokketo_spam_bot.session  # Sessione Telegram (creata al primo avvio)
```

## 🔒 Sicurezza

**NON CONDIVIDERE MAI:**
- File `.env` (contiene le tue credenziali)
- File `.session` (contiene la tua sessione Telegram)

Questi file sono già nel `.gitignore` per evitare di caricarli su Git.

## 📞 Supporto

Per problemi o domande, contatta: @Lokketo su Telegram

---

**Buon spam! 🚀**
