import os
import logging
from pypdf import PdfWriter, PdfReader

#___
#Logging
#---

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("merge.log", encoding='utf-8'),
              logging.StreamHandler()
        ]
)

#---
# Dateien Finden
#---

def find_pdfs(folder):
    pdfs = [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.lower().endswith(".pdf")
    ]
    pdfs.sort()
    logging.info(f"{len(pdfs)} PDF-Dateien gefunden")
    return pdfs

def merge_pdfs(input_folder, output_file):
    writer = PdfWriter()
    pdfs = find_pdfs(input_folder)

    if not pdfs:
        logging.warning("Keine PDFs gefunden")
        return
    
    total = len(pdfs)
    logging.info(f"Starte Zusammenführung von {total} PDFs")

    for index, pdf_path in enumerate(pdfs, start=1):
        try:
            logging.info(f"[{index}/{total}] füge hinzu: {pdf_path}")
            writer.append(pdf_path)

        except Exception as e:
            logging.error(f"Fehler bei Datei {pdf_path}: {e}")

# Fortschrittsanzeige
        progress = int((index/total)*50)
        bar = "[" + "#" * progress + "-" * (50 - progress) + "]" 
        print(f"{bar} {index}/{total}", end="\r")

    print()

    writer.write(output_file)
    writer.close()

    logging.info(f"Zusammenführen abgeschlossen. Ergebnis: {output_file}")

#---
# Hauptprogramm
#---

if __name__ == "__main__":
    merge_pdfs(input_folder="/home/simonzmugg/OBS_Antrag_Mia_Paris_Norsen_Simon_Zmugg_2025/Simon_Zmugg_Unterlagen/", output_file="Unterlagen_SZ_Zusammengeführt.pdf")