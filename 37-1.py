import os

ARQUIVO = 'fibonacci.txt'

def gravar_fibonacci(n_termos: int):
   
    if os.path.exists(ARQUIVO):
        os.remove(ARQUIVO)
    
    a, b = 0, 1
    
    for i in range(n_termos):
        
        with open(ARQUIVO, 'a', encoding='utf-8') as f:
            f.write(f"{a}\n")
        
        
        a, b = b, a + b

def eh_impar(valor: int) -> int:
    """Valida se o número é ímpar. Retorna o número ou -1."""
    if valor % 2 != 0:
        return valor
    return -1

def ler_e_imprimir_impares():
    if not os.path.exists(ARQUIVO):
        print("Arquivo não encontrado.")
        return

    print("--- Números Ímpares da Sequência ---")
    with open(ARQUIVO, 'r', encoding='utf-8') as f:
        for linha in f:
            numero = int(linha.strip())
            resultado = eh_impar(numero)
            
            if resultado != -1:
                print(resultado)


def main():
   
    gravar_fibonacci(15)
    
    
    ler_e_imprimir_impares()

if __name__ == "__main__":
    main()
