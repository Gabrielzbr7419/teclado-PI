import pyautogui
import time

def gerador_pi():
    """Gera os dígitos do número Pi (Algoritmo de Spigot)."""
    q, r, t, k, n, l = 1, 0, 1, 1, 3, 3
    while True:
        if 4 * q + r - t < n * t:
            yield str(n)
            nr = 10 * (r - n * t)
            n = ((10 * (3 * q + r)) // t) - 10 * n
            q *= 10
            r = nr
        else:
            nr = (2 * q + r) * l
            nn = (q * (7 * k + 2) + r * l) // (t * l)
            q *= k
            t *= l
            l += 2
            k += 1
            n = nn
            r = nr

def configurar_usuario():
    print("--- Configuração do Robô de Pi ---")
    
    # Input para o tempo
    try:
        intervalo = float(input("Digite o intervalo entre as teclas (ex: 0.5 para meio segundo): "))
    except ValueError:
        print("Valor inválido. Usando padrão de 0.5 segundos.")
        intervalo = 0.5

    # Input para as teclas
    mapeamento = {}
    print("\nAgora, escolha qual tecla cada número (0-9) deve apertar.")
    print("Dica: Se quiser que todos os números apertem a mesma tecla, digite-a em todos.")
    
    for i in range(10):
        tecla = input(f"Tecla para o número {i}: ")
        # Se o usuário der Enter sem digitar nada, define uma tecla padrão (o próprio número)
        mapeamento[str(i)] = tecla if tecla != "" else str(i)
    
    return intervalo, mapeamento

def executar():
    intervalo, mapeamento = configurar_usuario()
    
    print("\n--- TUDO PRONTO ---")
    print("O programa iniciará em 5 segundos!")
    print("Clique na janela onde as teclas devem ser digitadas.")
    time.sleep(5)
    
    digitos = gerador_pi()
    
    try:
        for digito in digitos:
            if digito in mapeamento:
                tecla_para_apertar = mapeamento[digito]
                pyautogui.press(tecla_para_apertar)
                print(f"Pi: {digito} -> Apertando: {tecla_para_apertar}")
            
            time.sleep(intervalo)
    except KeyboardInterrupt:
        print("\nEncerrado pelo usuário.")

if __name__ == "__main__":
    executar()