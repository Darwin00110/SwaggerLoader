# SwaggerLoader

> Pare de abrir o Swagger na mão. Pressione uma tecla.

Ferramenta de linha de comando que automatiza o acesso ao Swagger/OpenAPI durante o desenvolvimento de APIs — com suporte a ambiente local, deploy remoto e inicialização automática com o Windows.

---

## O problema

Todo desenvolvedor que trabalha com APIs passa por isso várias vezes por dia:

1. Abre o navegador
2. Lembra (ou procura) a porta certa
3. Digita a URL do Swagger
4. Repete isso dezenas de vezes

São segundos que viram minutos. Minutos que quebram o fluxo.

**SwaggerLoader resolve isso com uma tecla.**

---

## Como funciona

```bash
# Ambiente local — abre http://localhost:5000/swagger/index.html ao pressionar DEL
SwaggerLoader.exe -l del 5000

# Ambiente deploy — abre a URL completa ao pressionar DEL
SwaggerLoader.exe -d del https://api.exemplo.com/swagger

# Iniciar junto com o Windows usando a última configuração salva
SwaggerLoader.exe --config true

# Desativar inicialização automática
SwaggerLoader.exe --config false
```

Pressione `ESC` a qualquer momento para encerrar o programa.

---

## Funcionalidades

- Hotkey configurável para abrir o Swagger instantaneamente
- Modo local (`-l`) com porta configurável
- Modo deploy (`-d`) com URL completa
- Configuração persistida em JSON — sem reconfigurar a cada uso
- Inicialização automática com o Windows via `--config`
- Distribuível como executável único sem dependência de Python

---

## Decisões técnicas

**Por que Python?**
Acesso a hotkeys globais, automação de browser e manipulação de arquivos do sistema — Python resolve isso com bibliotecas maduras e código enxuto.

**Por que Nuitka?**
Compila Python em executável nativo C — sem necessidade de instalar Python na máquina do usuário. Distribuição em arquivo único via `--onefile`.

**Por que salvar em JSON?**
Configuração persistida entre sessões sem banco de dados. O programa carrega a última configuração automaticamente se nenhum parâmetro for informado.

**Por que `Program Files`?**
Instalação em local padrão do sistema, com elevação UAC solicitada automaticamente pelo executável via manifest do Nuitka — sem código de elevação manual.

---

## Como compilar

**Requisitos**
- Python 3.10
- Nuitka (`pip install nuitka`)
- Compilador MinGW-w64 (incluso na pasta `Driver/`)

**Compilação**

```bash
python -m nuitka --onefile --windows-uac-admin SwaggerLoader.py
```

O executável gerado (`SwaggerLoader.exe`) já inclui solicitação de privilégio administrativo e não requer Python instalado.

---

## Estrutura do projeto

```
SwaggerLoader/
├── SwaggerLoader.py       # código principal
├── SwaggerLoader.exe      # executável compilado
├── Driver/                # compilador MinGW-w64 para o Nuitka
├── SwaggerLoader.dist/    # arquivos de distribuição
└── SwaggerLoader.build/   # arquivos intermediários de build
```

---

## Stack

`Python` `Nuitka` `keyboard` `JSON` `Windows API (UAC)`

---

## Contexto

SwaggerLoader nasceu de uma necessidade real durante o desenvolvimento de APIs com ASP.NET Core — repetir o acesso ao Swagger dezenas de vezes por dia quebrava o ritmo de trabalho.

A solução foi automatizar o que era repetitivo e transformar uma ação de quatro passos em uma tecla.

Projeto desenvolvido por [Darwin](https://github.com/Darwin00110) como parte do ecossistema de ferramentas de produtividade para desenvolvimento backend.
