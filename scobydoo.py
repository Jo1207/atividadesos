import os
os.rmdir("Projetos/historia.txt")

os.mkdir("Projetos")
print("Pasta criada!")

arquivos = os.listdir()
for item in arquivos:
    print(item)

os.rename("Projetos/ciencias.txt", "Projetos/historia.txt")

if os.path.exists("historia.txt"):
    os.remove("historia.txt")
    print("Arquivo apagado")
else:
    print("Arquivo não encontrado")




























