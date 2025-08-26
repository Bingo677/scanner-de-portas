import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from colorama import init, Fore, Style

# Inicializa cores no terminal
init(autoreset=True)

# Lista global para resultados
abertas = []
fechadas = []

# Função para escanear uma porta
def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((ip, port))
        print(Fore.GREEN + f"[ABERTA] Porta {port}")
        abertas.append(port)
    except:
        print(Fore.RED + f"[FECHADA] Porta {port}")
        fechadas.append(port)
    finally:
        s.close()

# Entrada do usuário
ip = input("Digite o IP ou host: ")
porta_inicial = int(input("Porta inicial: "))
porta_final = int(input("Porta final: "))

total_portas = porta_final - porta_inicial + 1
print(Fore.CYAN + f"\nIniciando scan de {total_portas} portas em {ip}...\n")

# Multithreading
with ThreadPoolExecutor(max_workers=100) as executor:
    futures = {executor.submit(scan_port, ip, port): port for port in range(porta_inicial, porta_final+1)}
    for i, future in enumerate(as_completed(futures), 1):
        print(Fore.YELLOW + f"Progresso: {i}/{total_portas} portas verificadas", end='\r')

# Resumo final
print("\n\n" + Fore.CYAN + "Scan finalizado!")
print(Fore.GREEN + f"Portas abertas: {len(abertas)} -> {abertas}")
print(Fore.RED + f"Portas fechadas: {len(fechadas)} -> {fechadas}")

#  resultados em arquivo
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"scan_{ip}_{timestamp}.txt"
with open(filename, "w") as f:
    f.write(f"Scan de portas em {ip}\n")
    f.write(f"Total de portas verificadas: {total_portas}\n")
    f.write(f"Portas abertas ({len(abertas)}): {abertas}\n")
    f.write(f"Portas fechadas ({len(fechadas)}): {fechadas}\n")

print(Fore.CYAN + f"\nResultados salvos em {filename}")