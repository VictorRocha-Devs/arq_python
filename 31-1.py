import os

valor: int = 0
arq: str = 'exercício_31.txt'
dir_path: str = 'temp/' 

def gravar():
    global valor, arq, dir_path
    
    
    caminho_arquivo = os.path.join(dir_path, arq)
    enc = 'utf-8'

    
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

  
    tipo = 'a' if os.path.isfile(caminho_arquivo) else 'w'
            
    with open(caminho_arquivo, tipo, encoding=enc) as f: 
       for num in range(10, 151):
           linha = f"{num ** 2}\n"
           f.write(linha)

def main():
    gravar()

if __name__ == "__main__":
    main()
