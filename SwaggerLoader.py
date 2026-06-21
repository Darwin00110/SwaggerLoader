import os, sys
import keyboard
import webbrowser
import json, pathlib
args = sys.argv

pathJson = pathlib.Path(r"C:\Program Files\SwaggerLoader\config.json")
dirJson = os.path.abspath(path=os.path.join(pathJson, ".."))

Usuario = os.environ.get("USERNAME")
pathConfig_Boot = os.path.abspath(path=os.path.join(rf"C:\Users\{Usuario}\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup"))

def InitHook_Local():
    webbrowser.open(f"http://localhost:{args[3]}/swagger/index.html")
def InitHook_Deploy():
    webbrowser.open(args[3])
def CarregarConfig():
    if(not os.path.exists(pathJson)):
        print("Arquivo de configuração esta sendo criado")
        os.makedirs(dirJson, exist_ok=True)
        config_padrao = {"Modo": "-l", "Hotkey": "del", "Port": "5000", "URL": ""}
        with open(pathJson, 'w') as file:
            json.dump(config_padrao, file)
    else:
        with open(pathJson, 'r') as file:
            DataUser = json.load(file)
            return DataUser

def CarregarConfiguracoes_BOOT():
    if(not os.path.exists(path=os.path.join(pathConfig_Boot, "SwaggerLoader.exe"))):
        pathExecutavel = os.path.abspath(os.path.join(__file__, "..", "SwaggerLoader.exe"))
        if(not os.path.exists(pathExecutavel)):
            print("")
        os.system(f"copy {pathExecutavel} {pathConfig_Boot}")


def Painel_Info_Not_Executable():
    print(fr"""
          
$$$$$$$$\ $$$$$$$\  $$$$$$$\   $$$$$$\  $$$$$$$\  
$$  _____|$$  __$$\ $$  __$$\ $$  __$$\ $$  __$$\ 
$$ |      $$ |  $$ |$$ |  $$ |$$ /  $$ |$$ |  $$ |
$$$$$\    $$$$$$$  |$$$$$$$  |$$ |  $$ |$$$$$$$  |
$$  __|   $$  __$$< $$  __$$< $$ |  $$ |$$  __$$< 
$$ |      $$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |  $$ |
$$$$$$$$\ $$ |  $$ |$$ |  $$ | $$$$$$  |$$ |  $$ |
\________|\__|  \__|\__|  \__| \______/ \__|  \__|
                                                                                          
                                                  
------------INFO---------------
 parece que o arquivo executavel do programa nn foi extraido ou esta corrompido, 
 favor copiar o repositorio novamente ou faça os passos a seguir.
          
1--- Tenha o python instalado na sua maquina, obs: (de prioridade para o python 3.10.0)
2--- Instale o Nuitka para compilar o projeto, obs: para baixar faça (pip install nuitka, e execute o compilador do C++ no computador
que esta em  {os.path.abspath(os.path.join(__file__, ".." "Driver" ))}) 
3--- Com o python instalado abra o cmd e digite 'python -m nuitka --onefile SwaggerLoader.py' no diretorio do projeto
se estiver fora da pasta vai dar erro
4--- Execute o arquivo SwaggerLoader.exe
--------------------------------
 
""")


def Load_Painel_Info():
        print(r"""
 $$$$$$\                                                                        $$\                                $$\                     
$$  __$$\                                                                       $$ |                               $$ |                    
$$ /  \__|$$\  $$\  $$\  $$$$$$\   $$$$$$\   $$$$$$\   $$$$$$\   $$$$$$\        $$ |      $$$$$$\   $$$$$$\   $$$$$$$ | $$$$$$\   $$$$$$\  
\$$$$$$\  $$ | $$ | $$ | \____$$\ $$  __$$\ $$  __$$\ $$  __$$\ $$  __$$\       $$ |     $$  __$$\  \____$$\ $$  __$$ |$$  __$$\ $$  __$$\ 
 \____$$\ $$ | $$ | $$ | $$$$$$$ |$$ /  $$ |$$ /  $$ |$$$$$$$$ |$$ |  \__|      $$ |     $$ /  $$ | $$$$$$$ |$$ /  $$ |$$$$$$$$ |$$ |  \__|
$$\   $$ |$$ | $$ | $$ |$$  __$$ |$$ |  $$ |$$ |  $$ |$$   ____|$$ |            $$ |     $$ |  $$ |$$  __$$ |$$ |  $$ |$$   ____|$$ |      
\$$$$$$  |\$$$$$\$$$$  |\$$$$$$$ |\$$$$$$$ |\$$$$$$$ |\$$$$$$$\ $$ |            $$$$$$$$\\$$$$$$  |\$$$$$$$ |\$$$$$$$ |\$$$$$$$\ $$ |      
 \______/  \_____\____/  \_______| \____$$ | \____$$ | \_______|\__|            \________|\______/  \_______| \_______| \_______|\__|      
                                  $$\   $$ |$$\   $$ |                                                                                     
                                  \$$$$$$  |\$$$$$$  |                                                                                     
                                   \______/  \______/                                                                                      

          
--------------------------------------INFO---------------------------------------------
obs: Caso o usuario não insira parametro nenhum o programa carrega a configuração padrão
Modo Local
Porta 5000
URL vazia
Hotkey 'delete'   

1--- Parametro de localização ex: ('-l' , '-d') o -l é para um teste local onde o usuario so tem que informar a porta
Ja o parametro -d é para um link em deploy o usuario é OBRIGADO a informar a url toda

2--- Hotkey ex: (del, 'f', tab, home) NÃO INFORME A TECLA esc ela é usada para fechar o programa
3--- Port ex: Informe a porta onde a API esta funcionando, caso tenha selecionado o parametro -d informe a url completa
4--- Parametro para Configuração padrão ex: (-config) Caso o usuario queira usar a configuração passada sempre que ligar o computador
Será salvo em um JSON, obs: SOMENTE 1 configuração por vez, e para desligar a configuração so rode 'swaggerloader --config false'
          
          """)


if __name__ == "__main__":
    if len(args) > 1:
        if args[1] == "-config":
            CarregarConfiguracoes_BOOT()
            exit(0)
        elif args[1] in ("-l", "-d"):
            if len(args) < 4:
                print("Erro: parâmetros insuficientes. Use: -l/-d <hotkey> <porta/url>")
                exit(1)
            
            if args[1] == "-l":
                keyboard.add_hotkey(args[2], InitHook_Local)
                NewDataUser = {"Modo": args[1], "Hotkey": args[2], "Port": args[3]}
            if args[1] == "-d":
                keyboard.add_hotkey(args[2], InitHook_Deploy)
                NewDataUser = {"Modo": args[1], "Hotkey": args[2], "URL": args[3]}
            
            keyboard.add_hotkey('esc', lambda: os._exit(0))
            print("pressione esc para fechar o programa")
            
            with open(pathJson, 'w') as file:
                json.dump(NewDataUser, file)
                print(NewDataUser)
            
            keyboard.wait()
        else:
            print(f"Parâmetro inválido: {args[1]}")
            exit(1)
    else:
        Load_Painel_Info()
    
    CarregarConfig()