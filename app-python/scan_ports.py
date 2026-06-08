import socket
import sys
from datetime import datetime
from pathlib import Path

PORTS = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8000: "Serveur local"
}

CIBLES_AUTORISEES = ["127.0.0.1", "localhost"]
LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "scans.log"

def ecrire_log(message):
    LOG_FILE.parent.mkdir(exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} - {message}\n")

if len(sys.argv) < 2:
    print("Erreur : veuillez entrer une IP ou un domaine.")
    sys.argv.exit(1)

cible = sys.argv[1].strip()
if cible not in CIBLES_AUTORISEES:
    print("SECURITE : cible non autorisee. Utilisez 127.0.0.1 ou localhost.")
    ecrire_log(f"REFUS - cible non autorisee : {cible}")
    sys.exit(2)

ip = socket.gethostbyname(cible)
print(f"Cible : {cible}")
print(f"Adresse IP : {ip}")
print("-----------------------")
ecrire_log(f"DEBUT scan cible={cible} ip={ip}")

for port, service in PORTS.items():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    resultat = s.connect_ex((ip, port))
    if resultat == 0:
        ligne = f"[OUVERT] Port {port} ({service})"
    else:
        ligne = f"[FERME] Port {port} ({service})"
        
    print(ligne)
    ecrire_log(ligne)
    s.close()

ecrire_log(f"FIN scan cible={cible}")