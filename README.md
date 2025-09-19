# 🎬 Traduttore SRT - Sottotitoli Automatici

Un potente script Python per tradurre automaticamente file di sottotitoli SRT dall'inglese all'italiano utilizzando Google Translate.

## 📋 Descrizione

Questo progetto nasce dall'esigenza di tradurre rapidamente e automaticamente file di sottotitoli per serie TV, film e qualsiasi contenuto video. Lo script è versatile e funziona con qualsiasi file SRT in inglese, traducendolo automaticamente in italiano.

### ✨ Caratteristiche principali

- 🌐 **Traduzione automatica**: Utilizza Google Translate tramite la libreria `deep-translator`
- 📁 **Elaborazione batch**: Traduce automaticamente tutti i file `.srt` presenti nella directory
- 🔄 **Gestione errori robusta**: Sistema di retry automatico per problemi di rete
- ⏱️ **Rate limiting**: Pausa intelligente tra le richieste per evitare blocchi
- 📊 **Progress tracking**: Barra di progresso dettagliata per ogni file
- 🎯 **Preservazione formato**: Mantiene perfettamente timing e numerazione originali
- 🛡️ **Backup automatico**: I file originali rimangono intatti
- 🔤 **Encoding UTF-8**: Gestione corretta dei caratteri speciali

## 🚀 Installazione

### Prerequisiti

- **Python 3.7+** (testato con Python 3.13)
- **Connessione internet** (per le traduzioni)

### Procedura di installazione

1. **Scarica i file del progetto** nella cartella che contiene i tuoi file SRT:
   ```bash
   # Assicurati di essere nella directory che contiene i file .srt
   cd "percorso/alla/tua/cartella/con/file/srt"
   ```

2. **Installa le dipendenze**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verifica l'installazione**:
   ```bash
   python traduttore_srt.py
   ```

## 📂 Struttura del progetto

```
tua-cartella-srt/
├── traduttore_srt.py          # Script principale
├── requirements.txt           # Dipendenze Python
├── README.md                 # Questo file
├── episodio1.srt             # I tuoi file SRT originali
├── film.srt
├── serie_tv.srt
├── ...
└── srt_tradotti/             # Directory creata automaticamente
    ├── episodio1.ita.srt     # File tradotti
    ├── film.ita.srt
    ├── serie_tv.ita.srt
    └── ...
```

## 🎯 Utilizzo

### Utilizzo base

Posizionati nella cartella che contiene i file SRT e esegui:

```bash
python traduttore_srt.py
```

Lo script:
1. 🔍 Rileva automaticamente tutti i file `.srt` nella directory corrente
2. 📁 Crea la cartella `srt_tradotti` se non esiste
3. 🔄 Traduce ogni file dall'inglese all'italiano
4. 💾 Salva i file tradotti con suffisso `.ita.srt`
5. 📊 Mostra un riepilogo finale delle operazioni

### Esempio di output

```
🎬 Traduttore SRT per Sottotitoli
Traduce automaticamente i sottotitoli dall'inglese all'italiano

🚀 Avvio traduttore SRT - Inglese → Italiano
==================================================
✓ Creata directory: srt_tradotti
📁 Trovati 5 file SRT da tradurre:
   • film_azione.srt
   • serie_tv_episodio1.srt
   • documentario.srt
   • ...

🔄 Inizio traduzione...

[1/5] ========================================
📖 Leggendo file: film_azione.srt
✓ Trovati 892 sottotitoli
🔄 Traducendo in italiano...
Traduzione: 100%|████████████| 892/892 [10:15<00:00, 1.45sub/s]
✅ File tradotto salvato: srt_tradotti/film_azione.ita.srt

...

==================================================
📊 RIEPILOGO TRADUZIONE
✅ File tradotti con successo: 5
❌ File con errori: 0
📁 File salvati in: srt_tradotti/

🎉 Traduzione completata!
```

## ⚙️ Configurazione avanzata

### Personalizzazione parametri

Puoi modificare i parametri di traduzione editando il file `traduttore_srt.py`:

```python
# Nella funzione main(), modifica questi valori:
traduttore = TraduttoreSRT(
    lingua_destinazione='it',    # Lingua di destinazione
    pausa_tra_richieste=0.5     # Secondi di pausa tra richieste
)
```

### Lingue supportate

Il traduttore supporta tutte le lingue di Google Translate. Alcuni codici comuni:
- `it` - Italiano
- `es` - Spagnolo  
- `fr` - Francese
- `de` - Tedesco
- `pt` - Portoghese
- `ru` - Russo
- `ja` - Giapponese
- `ko` - Coreano

## 🎥 Casi d'uso

Questo strumento è perfetto per:

- **Serie TV**: Episodi di qualsiasi serie televisiva
- **Film**: Lungometraggi e cortometraggi
- **Documentari**: Contenuti educativi e informativi
- **Anime**: Sottotitoli per animazioni giapponesi
- **Contenuti YouTube**: Video con sottotitoli SRT
- **Corsi online**: Materiale didattico e formativo

## 🛠️ Risoluzione problemi

### Errori comuni

**❌ "No module named 'deep_translator'"**
```bash
pip install -r requirements.txt
```

**❌ "Nessun file .srt trovato"**
- Verifica di essere nella directory corretta
- Controlla che i file abbiano estensione `.srt`
- Assicurati che i file non abbiano già il suffisso `.ita.srt`

**❌ Errori di traduzione**
- Verifica la connessione internet
- Lo script riproverà automaticamente 3 volte
- In caso di fallimento, mantiene il testo originale

**❌ Rate limiting di Google**
- Aumenta il valore di `pausa_tra_richieste`
- Riavvia lo script dopo qualche minuto

### Performance

- **Velocità**: ~1.5 sottotitoli/secondo (dipende dalla connessione)
- **Tempo stimato**: 
  - Film (90 min): ~10-15 minuti
  - Episodio TV (45 min): ~8-12 minuti
  - Documentario (60 min): ~10-15 minuti
- **Memoria**: Utilizzo minimo, elabora un sottotitolo alla volta

## 📋 Dipendenze

Il progetto utilizza le seguenti librerie Python:

```
deep-translator==1.11.4    # Traduzione tramite Google Translate
tqdm==4.66.1               # Barre di progresso
requests==2.31.0           # Richieste HTTP
```

## 🤝 Contributi

I contributi sono benvenuti! Per contribuire:

1. Fai un fork del progetto
2. Crea un branch per la tua feature (`git checkout -b feature/AmazingFeature`)
3. Committa le modifiche (`git commit -m 'Add some AmazingFeature'`)
4. Pusha il branch (`git push origin feature/AmazingFeature`)
5. Apri una Pull Request

## 📄 Licenza

Questo progetto è distribuito sotto licenza MIT. Vedi il file `LICENSE` per maggiori dettagli.

## ⚠️ Disclaimer

- Questo strumento utilizza Google Translate, quindi la qualità della traduzione dipende dal servizio
- Rispetta i termini di servizio di Google Translate
- Per uso commerciale, considera l'utilizzo delle API ufficiali di Google
- I file originali non vengono mai modificati

## 🎯 Roadmap

- [ ] Supporto per più formati di sottotitoli (VTT, ASS)
- [ ] Interfaccia grafica (GUI)
- [ ] Traduzione offline con modelli locali
- [ ] Correzione automatica di errori comuni
- [ ] Supporto per traduzioni personalizzate/glossari
- [ ] Modalità interattiva per scegliere file specifici

---

**Sviluppato con ❤️ per la comunità di appassionati di film, serie TV e contenuti multimediali**
