# 🚀 Setup Bot su Replit - Guida Completa

## Passo 1: Crea Account Replit

1. Vai su https://replit.com
2. Clicca "Sign Up"
3. Registrati con:
   - Email
   - Oppure Google/GitHub
4. ✅ Nessuna carta richiesta!

---

## Passo 2: Crea Nuovo Repl

1. Clicca il pulsante **"+ Create Repl"**
2. Seleziona **"Python"** come template
3. Nome del Repl: `lokketo-spam-bot` (o quello che vuoi)
4. Clicca **"Create Repl"**

---

## Passo 3: Carica i File del Bot

Nella sidebar sinistra vedrai l'albero dei file. Devi caricare questi file:

### File da caricare:

1. **`main.py`** ⭐ (file principale)
2. **`spam_bot.py`** (il bot)
3. **`keep_alive.py`** (mantiene attivo il bot)
4. **`requirements.txt`** (dipendenze)
5. **`message.txt`** (il messaggio da inviare)
6. **`.env`** (configurazione)

### Come caricare:

**Opzione A - Drag & Drop:**
- Trascina i file dalla cartella `Spammer Bot` sul tuo PC
- Rilasciali nella sidebar di Replit

**Opzione B - Copia/Incolla:**
1. Clicca "Add file" (icona +)
2. Crea ogni file
3. Copia il contenuto dal tuo PC
4. Incolla in Replit

---

## Passo 4: Configura le Variabili d'Ambiente

⚠️ **IMPORTANTE:** Non caricare il file `.env` direttamente (contiene credenziali sensibili)!

Invece:

1. Nella sidebar sinistra, clicca sull'icona **🔒 "Secrets"** (lucchetto)
2. Aggiungi queste variabili:

```
API_ID = 34005107
API_HASH = 9acd313fba4f8f73bcf0272c5d5f8fcc
PHONE_NUMBER = +393534348866
INTERVAL_MINUTES = 60
```

Per ogni variabile:
- Clicca "New Secret"
- Inserisci il nome (es: `API_ID`)
- Inserisci il valore (es: `34005107`)
- Clicca "Add Secret"

---

## Passo 5: Installa le Dipendenze

Replit dovrebbe installarle automaticamente quando clicchi "Run".

Se non lo fa, apri la **Shell** (tab in basso) e scrivi:

```bash
pip install -r requirements.txt
```

---

## Passo 6: Avvia il Bot

1. Assicurati che `main.py` sia selezionato
2. Clicca il pulsante verde **"Run"** in alto
3. Il bot si avvierà!

### Primo Avvio:

Ti chiederà il **codice di verifica** di Telegram:
1. Controlla i messaggi di Telegram
2. Inserisci il codice nella console di Replit
3. Se hai 2FA, inserisci la password

Dopo il primo login, la sessione verrà salvata!

---

## Passo 7: Mantieni il Bot Sempre Attivo

Replit spegne i progetti dopo 1 ora di inattività. Per evitarlo:

### Usa UptimeRobot (GRATIS):

1. Vai su https://uptimerobot.com
2. Crea account gratuito
3. Clicca "Add New Monitor"
4. Configura:
   - **Monitor Type:** HTTP(s)
   - **Friendly Name:** Lokketo Bot
   - **URL:** Copia l'URL del tuo Repl (lo vedi in alto quando il bot è in esecuzione)
     - Esempio: `https://lokketo-spam-bot.tuousername.repl.co`
   - **Monitoring Interval:** 5 minutes
5. Clicca "Create Monitor"

✅ Ora UptimeRobot farà un ping ogni 5 minuti e il bot rimarrà sempre attivo!

---

## 📊 Monitoraggio

### Vedere i Log:

Nella **Console** di Replit vedrai:
```
🚀 Starting Lokketo Spam Bot...
📱 Connecting to Telegram...
✅ Connected successfully!

🔍 Searching for groups in folders: Spam, SPAM1
   📁 Found target folder: 'Spam' (ID: 7)
   ...
```

### Riavviare il Bot:

Se devi riavviare:
1. Clicca "Stop" (icona stop in alto)
2. Clicca "Run" di nuovo

---

## 🔧 Modificare il Messaggio

Per cambiare il messaggio:
1. Apri `message.txt` in Replit
2. Modifica il testo
3. Salva (Ctrl+S)
4. Riavvia il bot

---

## ⚙️ Cambiare l'Intervallo

Per cambiare ogni quanto spamma:
1. Vai su **Secrets** (🔒)
2. Trova `INTERVAL_MINUTES`
3. Clicca "Edit"
4. Cambia il valore (es: `30` per 30 minuti)
5. Riavvia il bot

---

## ⚠️ Problemi Comuni

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Phone number required"
Controlla che `PHONE_NUMBER` sia nei Secrets

### "No groups found"
Verifica che i gruppi siano nelle cartelle "Spam" e "SPAM1" su Telegram

### Bot si spegne dopo 1 ora
Configura UptimeRobot (vedi Passo 7)

---

## ✅ Checklist Finale

- [ ] Account Replit creato
- [ ] Repl Python creato
- [ ] Tutti i file caricati
- [ ] Secrets configurati (API_ID, API_HASH, PHONE_NUMBER, INTERVAL_MINUTES)
- [ ] Dipendenze installate
- [ ] Bot avviato e autenticato
- [ ] UptimeRobot configurato
- [ ] Bot funzionante 24/7!

---

## 🎉 Fatto!

Il tuo bot ora gira su Replit 24/7 gratuitamente! 🚀

Per qualsiasi problema, controlla i log nella Console di Replit.

**Buon spam! 💼**
