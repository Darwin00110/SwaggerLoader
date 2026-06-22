import os, sys
import keyboard
import webbrowser
import json, pathlib
args = sys.argv

class SwaggerLoader:
    global pathJson, dirJson, Usuario, pathConfig_Boot, pathExecutavel

    pathJson = pathlib.Path(r"C:\Program Files\SwaggerLoader\config.json")
    dirJson = os.path.abspath(path=os.path.join(pathJson, ".."))
    Usuario = os.environ.get("USERNAME")
    pathConfig_Boot = pathlib.Path(rf"C:\Users\{Usuario}\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup")
    pathExecutavel = os.path.abspath(os.path.join(__file__, "..", "SwaggerLoader.exe"))

    @staticmethod
    def InitHook_Local(porta: str):
        webbrowser.open(f"http://localhost:{porta}/swagger/index.html")
    @staticmethod
    def InitHook_Deploy(url: str):
        webbrowser.open(url)

    @staticmethod
    def CarregarConfig():
        if(not os.path.exists(pathJson)):
            print("Arquivo de configuração esta sendo criado, utilizando dados fornecidos para configuração padrão")
            os.makedirs(dirJson, exist_ok=True)
            if(args[1] == "-l"):
                config_padrao = {"Modo": args[1], "Hotkey": args[2], "Port": args[3], "URL": ""}
            elif(args[1] == "-d"):
                config_padrao = {"Modo": args[1], "Hotkey": args[2], "Port": "", "URL": args[3]}
            with open(pathJson, 'w') as file:
                json.dump(config_padrao, file)
        else:
            with open(pathJson, 'r') as file:
                DataUser = json.load(file)
            SwaggerLoader.RegistrarHookKey(DataUser["Modo"], DataUser["Hotkey"], DataUser["Port"], DataUser["URL"])
    @staticmethod
    def RegistrarHookKey(Modo, key, porta: str, url: str):
        match Modo:
            case "-l":
                keyboard.add_hotkey(key, lambda: SwaggerLoader.InitHook_Local(porta))
                keyboard.add_hotkey("esc", lambda: os._exit(0))
            case "-d":
                keyboard.add_hotkey(key, lambda: SwaggerLoader.InitHook_Deploy(url))
                keyboard.add_hotkey("esc", lambda: os._exit(0))
        print(f"Pressione esc para sair do programa, Hook no botão {key}")
        keyboard.wait()       

    def __init__(self, ParametroDeLocalizacao: str, Hotkey: str, Porta: str, URL: str):
        self.ParametroDeLocalizacao = ParametroDeLocalizacao
        self.Hotkey = Hotkey
        self.Porta = Porta
        self.URL = URL 
        self.configuracao = False
        if(ParametroDeLocalizacao != "-l" and ParametroDeLocalizacao != "-d"):
            print(f"Parametro invalido: {ParametroDeLocalizacao}")
            exit(0)
        if(Porta == "" and URL == ""):
            print("Insira uma porta valida ou uma URL valida, as duas não podem estar vazias")
        if(Hotkey == ""):
            print("Insira uma tecla valida, não pode estar vazia")
    def SalvarConfig(self):
        if(not os.path.exists(pathJson)):
            SwaggerLoader.Painel_Info_Not_Executable(pathExecutavel)
        NewDataUser = {"Modo": self.ParametroDeLocalizacao, "Hotkey": self.Hotkey, "Port": self.Porta, "URL": self.URL}
        with open(pathJson, 'w') as file:
            json.dump(NewDataUser, file)
        os._exit(0)
    def initProgram(self):
        if(self.ParametroDeLocalizacao == "-l"):
            keyboard.add_hotkey(self.Hotkey, lambda: SwaggerLoader.InitHook_Local(self.Porta))
            keyboard.add_hotkey("esc", self.SalvarConfig)
            print(f"Pressione esc para sair do programa, Hook no botão {self.Hotkey}")
            keyboard.wait()
        if(self.ParametroDeLocalizacao == "-d"):
            keyboard.add_hotkey(self.Hotkey, lambda: SwaggerLoader.InitHook_Deploy(self.URL))
            keyboard.add_hotkey("esc", self.SalvarConfig)
            print(f"Pressione esc para sair do programa, Hook no botão {self.Hotkey}")
            keyboard.wait()
    @staticmethod
    def CarregarConfiguracoes_BOOT(configuracao):
        configuracao = str(configuracao).upper()
        match configuracao:
            case "TRUE":
                configuracao = True
            case "FALSE":
                configuracao = False
            case _:
                print(f"Error: Tipo invalido: {configuracao}")
                os._exit(0)
        if(configuracao == True):
            if(not os.path.exists(path=os.path.join(pathConfig_Boot, "SwaggerLoader.exe"))):
                if(not os.path.exists(pathExecutavel)):
                    SwaggerLoader.Painel_Info_Not_Executable(pathExecutavel)
                    exit(0)
                os.system(f'copy "{pathExecutavel}" "{pathConfig_Boot}"')
                print("Processo finalisado, agora o swaggerloader iniciara junto do sistema")
            else:
                print("O executavel ja será iniciado junto do sistema, para desativa-lo envie o comando: 'swaggerloader --config false'")
        else:
            if(os.path.exists(path=os.path.join(pathConfig_Boot, "SwaggerLoader.exe"))):
                os.remove(path=os.path.join(pathConfig_Boot, "SwaggerLoader.exe"))
                print("executavel excluido da inicialização, use --config true para ativa-lo novamente")

    @staticmethod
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
    obs: Caso o usuario não insira parametro nenhum o programa carrega a configuração padrão,
    ou sobreescreve com os ultimos dados que o usuario inseriu
    Modo Local
    Porta 5000
    URL vazia
    Hotkey 'del'   

    1--- Parametro de localização ex: ('-l' , '-d') o -l é para um teste local onde o usuario so tem que informar a porta
    Ja o parametro -d é para um link em deploy o usuario é OBRIGADO a informar a url toda

    2--- Hotkey ex: (del, 'f', tab, home) NÃO INFORME A TECLA 'ESC' ela é usada para fechar o programa
    3--- Port ex: Informe a porta onde a API esta funcionando, caso tenha selecionado o parametro -d informe a url completa
    4--- Parametro para Configuração padrão ex: (--config) Caso o usuario queira usar a configuração passada sempre que ligar o computador
    Será salvo em um JSON, obs: SOMENTE 1 configuração por vez, e para desligar a configuração so rode 'swaggerloader --config false ou swaggerloader --config true'

""")

    @staticmethod
    def Painel_Info_Not_Executable(pathExecutavel):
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

    Arquivo Executavel não encontrado, Baixe no link https://github.com/Darwin00110/SwaggerLoader/releases/tag/v.1.0.0 e insira no {os.path.abspath(os.path.join(pathExecutavel, '..'))}

    ----------------2 OPÇÃO----------------------          
    1--- Tenha o python instalado na sua maquina, obs: (de prioridade para o python 3.10.0)
    2--- Instale o Nuitka para compilar o projeto, obs: para baixar faça (pip install nuitka, e execute o compilador do C++ no computador
    que esta em  {os.path.abspath(os.path.join(__file__, "..", "Driver" ))}) 
    3--- Com o python instalado abra o cmd e digite 'python -m nuitka --onefile SwaggerLoader.py' no diretorio do projeto
    se estiver fora da pasta vai dar erro
    4--- Execute o arquivo SwaggerLoader.exe
    --------------------------------

    """)
        
if __name__ == "__main__":
    args = sys.argv
    if len(args) > 1:
        if args[1] == "--help":
            SwaggerLoader.Load_Painel_Info()
        elif args[1] == "--config":
            if len(args) >= 3:
                SwaggerLoader.CarregarConfiguracoes_BOOT(args[2])
            else:
                print("Parametro não fornecido ou invalido, ex: (swaggerloader --config True)")
        elif args[1] in ("-l", "-d"):
            if len(args) >= 4:
                if args[1] == "-l":
                    DataUser = SwaggerLoader(args[1], args[2], args[3], "")
                    DataUser.initProgram()
                elif args[1] == "-d":
                    DataUser = SwaggerLoader(args[1], args[2], "", args[3])
                    DataUser.initProgram()
            else:
                print("Parametro não fornecido ou invalido.")
                os._exit(0)
        else:
            SwaggerLoader.Load_Painel_Info()
    else:
        SwaggerLoader.CarregarConfig()