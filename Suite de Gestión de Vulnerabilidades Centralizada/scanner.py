# agent/scanner.py
import requests # Necesitas pip install requests

def report_vulnerability(service, status):
    data = {'service': service, 'status': status, 'secret_key': 'AUDIT_2026'}
    # Envía los datos al puente PHP
    response = requests.post("http://tu-servidor/bridge.php", data=data)
    print(f"[*] Reporte enviado: {response.text}")

report_vulnerability("SSH", "Open/Weak Password")