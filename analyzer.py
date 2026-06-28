import re
import time
from collections import defaultdict

# --- CONFIGURACIÓN ---
LOG_FILE = "fake_auth.log"  # Archivo que vamos a monitorear
UMBRAL_FALLOS = 4           # Máximo de intentos fallidos permitidos
IP_FALLOS = defaultdict(int) # Diccionario para contar los fallos por IP (ej: {'192.168.1.50': 5})

print("[-] Iniciando monitoreo de logs... Buscando actividad sospechosa.")

def analizar_linea(linea):
    # Buscamos la frase típica de fallo de SSH
    if "Failed password" in linea:
        # Expresión regular para extraer la dirección IP de la línea
        ip_encontrada = re.search(r'from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', linea)
        
        if ip_encontrada:
            ip = ip_encontrada.group(1)
            IP_FALLOS[ip] += 1
            print(f"[!] Intento fallido detectado desde la IP: {ip} (Total: {IP_FALLOS[ip]})")
            
            # Si pasa el límite, disparamos la alerta
            if IP_FALLOS[ip] >= UMBRAL_FALLOS:
                generar_alerta(ip)

def generar_alerta(ip):
    mensaje = f"⚠️ [ALERTA DE SEGURIDAD] La IP {ip} ha superado el límite de {UMBRAL_FALLOS} intentos fallidos. Posible ataque de Fuerza Bruta."
    print("\n" + "="*60)
    print(mensaje)
    print("[-] ACCIÓN: Reportando IP y simulando bloqueo en Firewall...")
    print("="*60 + "\n")
    
    # Aquí guardamos la alerta en un archivo histórico para que quede registro
    with open("alerts.txt", "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - ALERTA: Fuerza bruta desde {ip}\n")
        
    # Limpiamos el contador para esa IP para no saturar de alertas repetidas enseguida
    IP_FALLOS[ip] = 0

# --- BUCLE PRINCIPAL (Lectura del archivo simulando tiempo real) ---
try:
    with open(LOG_FILE, "r") as f:
        # Leemos lo que ya existe en el archivo
        for linea in f:
            analizar_linea(linea)
            time.sleep(0.3) # Una pequeña pausa para ver el efecto en la terminal
            
except FileNotFoundError:
    print(f"[Error] El archivo {LOG_FILE} no existe. Crea primero el archivo de logs simulado.")
except KeyboardInterrupt:
    print("\n[-] Monitoreo detenido por el usuario.")
