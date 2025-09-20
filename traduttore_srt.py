#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script per tradurre file SRT dall'inglese all'italiano
Traduce tutti i file .srt nella directory corrente e crea nuovi file .ita.srt
Con funzionalità di resume: riprende dal file successivo all'ultimo tradotto
"""

import os
import re
import time
from typing import List, Tuple
from deep_translator import GoogleTranslator
from tqdm import tqdm

class TraduttoreSRT:
    def __init__(self, lingua_destinazione='it', pausa_tra_richieste=0.5):
        """
        Inizializza il traduttore SRT
        
        Args:
            lingua_destinazione (str): Codice lingua di destinazione (default: 'it' per italiano)
            pausa_tra_richieste (float): Secondi di pausa tra le richieste di traduzione
        """
        self.translator = GoogleTranslator(source='en', target=lingua_destinazione)
        self.lingua_dest = lingua_destinazione
        self.pausa = pausa_tra_richieste
        self.directory_output = "srt_tradotti"
        
    def crea_directory_output(self):
        """Crea la directory di output se non esiste"""
        if not os.path.exists(self.directory_output):
            os.makedirs(self.directory_output)
            print(f"✓ Creata directory: {self.directory_output}")
    
    def leggi_file_srt(self, percorso_file: str) -> List[Tuple[str, str, str]]:
        """
        Legge un file SRT e restituisce una lista di tuple (numero, timestamp, testo)
        
        Args:
            percorso_file (str): Percorso del file SRT
            
        Returns:
            List[Tuple[str, str, str]]: Lista di sottotitoli (numero, timestamp, testo)
        """
        sottotitoli = []
        
        try:
            with open(percorso_file, 'r', encoding='utf-8') as file:
                contenuto = file.read()
        except UnicodeDecodeError:
            # Prova con encoding alternativo se UTF-8 fallisce
            with open(percorso_file, 'r', encoding='latin-1') as file:
                contenuto = file.read()
        
        # Pattern regex per dividere i sottotitoli
        pattern = r'(\d+)\n([\d:,\s\-\>]+)\n(.*?)(?=\n\d+\n[\d:,\s\-\>]+\n|\n*$)'
        matches = re.findall(pattern, contenuto, re.DOTALL)
        
        for match in matches:
            numero = match[0].strip()
            timestamp = match[1].strip()
            testo = match[2].strip()
            
            if numero and timestamp and testo:
                sottotitoli.append((numero, timestamp, testo))
        
        return sottotitoli
    
    def traduci_testo(self, testo: str, max_tentativi: int = 3) -> str:
        """
        Traduce un testo con gestione degli errori e retry
        
        Args:
            testo (str): Testo da tradurre
            max_tentativi (int): Numero massimo di tentativi
            
        Returns:
            str: Testo tradotto o originale se la traduzione fallisce
        """
        for tentativo in range(max_tentativi):
            try:
                # Pausa per evitare rate limiting
                if tentativo > 0:
                    time.sleep(self.pausa * 2)  # Pausa più lunga nei retry
                
                risultato = self.translator.translate(testo)
                time.sleep(self.pausa)  # Pausa standard
                return risultato
                
            except Exception as e:
                if tentativo == max_tentativi - 1:
                    print(f"⚠️  Errore nella traduzione dopo {max_tentativi} tentativi: {str(e)}")
                    print(f"   Testo originale mantenuto: {testo[:50]}...")
                    return testo  # Restituisce il testo originale se tutti i tentativi falliscono
                else:
                    print(f"⚠️  Tentativo {tentativo + 1} fallito, riprovo...")
                    time.sleep(1)  # Pausa prima del retry
        
        return testo
    
    def traduci_file_srt(self, percorso_file: str) -> bool:
        """
        Traduce un singolo file SRT
        
        Args:
            percorso_file (str): Percorso del file SRT da tradurre
            
        Returns:
            bool: True se la traduzione è riuscita, False altrimenti
        """
        try:
            print(f"\n📖 Leggendo file: {percorso_file}")
            sottotitoli = self.leggi_file_srt(percorso_file)
            
            if not sottotitoli:
                print(f"❌ Nessun sottotitolo trovato in {percorso_file}")
                return False
            
            print(f"✓ Trovati {len(sottotitoli)} sottotitoli")
            
            # Crea il nome del file di output
            nome_file = os.path.basename(percorso_file)
            nome_senza_ext = os.path.splitext(nome_file)[0]
            file_output = os.path.join(self.directory_output, f"{nome_senza_ext}.ita.srt")
            
            print(f"🔄 Traducendo in italiano...")
            
            # Traduce ogni sottotitolo con barra di progresso
            sottotitoli_tradotti = []
            for numero, timestamp, testo in tqdm(sottotitoli, desc="Traduzione", unit="sub"):
                testo_tradotto = self.traduci_testo(testo)
                sottotitoli_tradotti.append((numero, timestamp, testo_tradotto))
            
            # Scrive il file tradotto
            with open(file_output, 'w', encoding='utf-8') as file:
                for i, (numero, timestamp, testo_tradotto) in enumerate(sottotitoli_tradotti):
                    file.write(f"{numero}\n")
                    file.write(f"{timestamp}\n")
                    file.write(f"{testo_tradotto}\n")
                    
                    # Aggiunge una riga vuota tra i sottotitoli (tranne l'ultimo)
                    if i < len(sottotitoli_tradotti) - 1:
                        file.write("\n")
            
            print(f"✅ File tradotto salvato: {file_output}")
            return True
            
        except Exception as e:
            print(f"❌ Errore durante la traduzione di {percorso_file}: {str(e)}")
            return False
    
    def file_gia_tradotto(self, percorso_file: str) -> bool:
        """
        Verifica se un file è già stato tradotto controllando se esiste il file .ita.srt corrispondente
        
        Args:
            percorso_file (str): Percorso del file SRT originale
            
        Returns:
            bool: True se il file è già stato tradotto, False altrimenti
        """
        nome_file = os.path.basename(percorso_file)
        nome_senza_ext = os.path.splitext(nome_file)[0]
        file_tradotto = os.path.join(self.directory_output, f"{nome_senza_ext}.ita.srt")
        return os.path.exists(file_tradotto)
    
    def trova_file_srt(self, directory: str = ".") -> List[str]:
        """
        Trova tutti i file .srt nella directory specificata, escludendo quelli già tradotti
        
        Args:
            directory (str): Directory da cercare (default: directory corrente)
            
        Returns:
            List[str]: Lista dei percorsi dei file SRT da tradurre
        """
        file_srt = []
        for file in os.listdir(directory):
            if file.lower().endswith('.srt') and not file.lower().endswith('.ita.srt'):
                percorso_completo = os.path.join(directory, file)
                file_srt.append(percorso_completo)
        
        return sorted(file_srt)
    
    def filtra_file_da_tradurre(self, file_srt: List[str]) -> Tuple[List[str], List[str]]:
        """
        Filtra i file SRT separando quelli già tradotti da quelli da tradurre
        
        Args:
            file_srt (List[str]): Lista di tutti i file SRT
            
        Returns:
            Tuple[List[str], List[str]]: (file_da_tradurre, file_gia_tradotti)
        """
        file_da_tradurre = []
        file_gia_tradotti = []
        
        for file in file_srt:
            if self.file_gia_tradotto(file):
                file_gia_tradotti.append(file)
            else:
                file_da_tradurre.append(file)
        
        return file_da_tradurre, file_gia_tradotti
    
    def traduci_tutti_i_file(self, directory: str = "."):
        """
        Traduce tutti i file SRT nella directory specificata, con funzionalità di resume
        
        Args:
            directory (str): Directory contenente i file SRT (default: directory corrente)
        """
        print("🎬 Traduttore SRT - Sottotitoli Automatici")
        print("🚀 Avvio traduttore SRT - Inglese → Italiano")
        print("=" * 50)
        
        # Crea directory di output
        self.crea_directory_output()
        
        # Trova tutti i file SRT
        tutti_file_srt = self.trova_file_srt(directory)
        
        if not tutti_file_srt:
            print("❌ Nessun file .srt trovato nella directory corrente")
            return
        
        # Filtra i file già tradotti da quelli da tradurre
        file_da_tradurre, file_gia_tradotti = self.filtra_file_da_tradurre(tutti_file_srt)
        
        print(f"📁 Trovati {len(tutti_file_srt)} file SRT totali:")
        
        if file_gia_tradotti:
            print(f"✅ File già tradotti: {len(file_gia_tradotti)}")
            for file in file_gia_tradotti:
                print(f"   ✓ {os.path.basename(file)}")
        
        if file_da_tradurre:
            print(f"🔄 File da tradurre: {len(file_da_tradurre)}")
            for file in file_da_tradurre:
                print(f"   • {os.path.basename(file)}")
        else:
            print("\n🎉 Tutti i file sono già stati tradotti!")
            print(f"📁 File tradotti disponibili in: {self.directory_output}/")
            return
        
        print(f"\n🔄 Inizio traduzione dei file rimanenti...")
        
        # Traduce solo i file non ancora tradotti
        successi = len(file_gia_tradotti)  # Conta anche quelli già tradotti
        fallimenti = 0
        
        for i, file_srt in enumerate(file_da_tradurre, 1):
            print(f"\n[{i}/{len(file_da_tradurre)}] " + "=" * 40)
            
            if self.traduci_file_srt(file_srt):
                successi += 1
            else:
                fallimenti += 1
        
        # Riepilogo finale
        print("\n" + "=" * 50)
        print("📊 RIEPILOGO TRADUZIONE")
        print(f"✅ File tradotti con successo: {successi}")
        if len(file_gia_tradotti) > 0:
            print(f"   └─ Di cui già presenti: {len(file_gia_tradotti)}")
            print(f"   └─ Tradotti ora: {successi - len(file_gia_tradotti)}")
        print(f"❌ File con errori: {fallimenti}")
        print(f"📁 File salvati in: {self.directory_output}/")
        
        if successi > 0:
            print("\n🎉 Traduzione completata!")
            if len(file_da_tradurre) > 0:
                print("💡 Suggerimento: Se il programma si interrompe, riavvialo - riprenderà automaticamente dal file successivo!")
        else:
            print("\n⚠️  Nessun file è stato tradotto correttamente.")


def main():
    """Funzione principale"""
    print("🎬 Traduttore SRT - Sottotitoli Automatici")
    print("Traduce automaticamente i sottotitoli dall'inglese all'italiano")
    print("💡 Funzionalità RESUME: riprende automaticamente dal file successivo all'ultimo tradotto\n")
    
    # Crea il traduttore
    traduttore = TraduttoreSRT(lingua_destinazione='it', pausa_tra_richieste=0.5)
    
    # Avvia la traduzione di tutti i file
    traduttore.traduci_tutti_i_file()


if __name__ == "__main__":
    main()
