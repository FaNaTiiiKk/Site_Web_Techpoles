import socket
import sys
from datetime import datetime
from pathlib import Path

# Configuration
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
    """Enregistre un message horodaté dans le fichier de log."""
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat()} - {message}\n")
    except Exception as e:
        print(f"Impossible d'écrire dans les logs : {e}")

# 1. Demande interactive de la cible à l'utilisateur
print("--- Scanner de Ports Local ---")
cible = input("Veuillez entrer une IP ou un domaine (ex: 127.0.0.1) : ").strip()

# Vérification si l'entrée est vide
if not cible:
    print("Erreur : Vous n'avez rien entré.")
    sys.exit(1)

# 2. Vérification de la politique de sécurité
if cible not in CIBLES_AUTORISEES:
    print("SECURITE : cible non autorisee. Utilisez 127.0.0.1 ou localhost.")
    ecrire_log(f"REFUS - cible non autorisee : {cible}")
    sys.exit(2)

# 3. Résolution DNS sécurisée
try:
    ip = socket.gethostbyname(cible)
except socket.gaierror:
    print(f"Erreur : Impossible de résoudre le nom de domaine '{cible}'.")
    ecrire_log(f"ERREUR - Résolution DNS échouée pour : {cible}")
    sys.exit(3)

print("\n--- Lancement du Scan ---")
print(f"Cible      : {cible}")
print(f"Adresse IP : {ip}")
print("---------------------------------------")
ecrire_log(f"DEBUT scan cible={cible} ip={ip}")

# 4. Boucle de scan des ports
for port, service in PORTS.items():
    # Le bloc 'with' gère l'ouverture et la fermeture automatique du socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        resultat = s.connect_ex((ip, port))
        
        if resultat == 0:
            ligne = f"[OUVERT] Port {port} ({service})"
        else:
            ligne = f"[FERME]  Port {port} ({service})"
            
        print(ligne)
        ecrire_log(ligne)

ecrire_log(f"FIN scan cible={cible}")
print("---------------------------------------")
print("Scan terminé. Les résultats ont été enregistrés dans les logs.")