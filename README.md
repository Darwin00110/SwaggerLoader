# SwaggerLoader

SwaggerLoader e uma ferramenta pensada para simplificar o desenvolvimento de APIs em diferentes linguagens, eliminando a necessidade de abrir o Swagger manualmente a cada teste.

Ele automatiza o acesso ao Swagger/OpenAPI com uma tecla de atalho configuravel, funciona tanto em ambiente local quanto em ambiente hospedado e ainda pode iniciar junto com o Windows usando a ultima configuracao salva pelo usuario.

![alt](https://img.shields.io/badge/logo-javascript-red?logo=python&logoColor=red)
## Problema que ele resolve

Em muitos projetos de API, o desenvolvedor precisa:

- abrir o navegador;
- lembrar a URL correta;
- procurar o endpoint do Swagger;
- repetir isso varias vezes ao longo do dia.

Isso consome tempo, quebra o fluxo de desenvolvimento e deixa tarefas simples mais cansativas do que deveriam ser.

O SwaggerLoader resolve isso ao transformar o acesso ao Swagger em uma acao unica: pressionar uma tecla.

## O que o projeto faz

- Abre o Swagger automaticamente com uma hotkey configurada.
- Funciona em `modo local`, abrindo `http://localhost:PORTA/swagger/index.html`.
- Funciona em `modo deploy`, abrindo a URL completa informada pelo usuario.
- Salva a configuracao em arquivo JSON para reutilizacao futura.
- Permite iniciar junto com o Windows usando a ultima configuracao registrada.
- Pode ser empacotado em um executavel unico com Nuitka.

## Para quem foi feito

Este projeto foi pensado para:

- desenvolvedores que trabalham com varias APIs;
- equipes que precisam testar rotas com frequencia;
- pessoas que nao querem perder tempo abrindo Swagger manualmente;
- cenarios onde a API roda localmente ou em servidor remoto;
- profissionais que valorizam automacao simples e util no dia a dia.

## Como funciona

O fluxo e simples:

1. O usuario informa o modo de uso:
   - `-l` para ambiente local;
   - `-d` para ambiente deploy.
2. Define a hotkey.
3. Informa a porta ou a URL completa.
4. O programa salva a configuracao.
5. Ao pressionar a hotkey, o navegador abre o Swagger corretamente.
6. Se `--config true` for ativado, o executavel passa a iniciar junto com o Windows.

## Exemplo de uso

### Modo local

```bash
SwaggerLoader.exe -l del 5000
```

Ao pressionar `del`, o navegador abre:

```text
http://localhost:5000/swagger/index.html
```

### Modo deploy

```bash
SwaggerLoader.exe -d del https://api.exemplo.com/swagger
```

Ao pressionar `del`, o navegador abre a URL informada.

## Configuracao automatica de inicio

O projeto possui um mecanismo de inicializacao automatica via:

```bash
SwaggerLoader.exe --config true
```

Quando essa opcao esta ativa, o executavel e copiado para a pasta de inicializacao do Windows e passa a ser carregado toda vez que o usuario ligar o computador, mantendo a ultima hotkey e o ultimo modo configurados.

Para desativar:

```bash
SwaggerLoader.exe --config false
```

Isso remove o executavel da inicializacao automatica.

## Regras da hotkey

- A hotkey pode ser qualquer tecla valida, como `del`, `f`, `tab` ou `home`.
- Nao use `esc`, porque ela e reservada para sair do programa.
- O sistema sempre salva a ultima configuracao inserida.

## Como compilar

O projeto foi preparado para ser compilado com Nuitka.

### Requisitos

- Python instalado, de preferencia `3.10`.
- Nuitka instalado.
- Compilador C/C++ MinGW disponivel no ambiente.

### Passo a passo

1. Instale o Nuitka:

```bash
pip install nuitka
```

2. Garanta que o compilador MinGW esteja disponivel no Windows.

3. Se voce for manter o compilador dentro da pasta `Driver`, essa pasta deve apontar para a instalacao do MinGW que contem os executaveis de compilacao, como `gcc.exe` e `g++.exe`.

4. Execute o comando de compilacao na raiz do projeto:

```bash
python -m nuitka --onefile SwaggerLoader.py
```

5. Ao final, execute o `SwaggerLoader.exe` gerado.

## Sobre a pasta Driver

A pasta `Driver` representa a base do compilador C/C++ usado para gerar o executavel com Nuitka.

Para o uso correto:

- a pasta precisa conter uma instalacao funcional do MinGW-w64;
- o compilador deve estar acessivel para o Nuitka;
- se necessario, adicione o caminho do `bin` do MinGW ao `PATH` do Windows.

Em termos praticos, o importante nao e apenas ter a pasta, mas sim ter dentro dela um compilador que o Nuitka consiga usar para gerar o binario final.

## Estrutura do projeto

- `SwaggerLoader.py`: codigo principal da ferramenta.
- `SwaggerLoader.exe`: versao compilada para uso final.
- `Driver/`: base do compilador C/C++ usado no processo de compilacao.
- `SwaggerLoader.dist/`: arquivos gerados pela compilacao.
- `SwaggerLoader.build/`: arquivos intermediarios de build.

## Valor do projeto

O maior valor do SwaggerLoader esta em reduzir atrito no desenvolvimento.

Em vez de abrir o Swagger manualmente toda vez, o usuario ganha:

- mais velocidade para testar APIs;
- menos cliques repetitivos;
- menos erro humano ao digitar URL ou porta;
- uma experiencia mais fluida para ambientes locais e remotos;
- uma ferramenta simples, util e focada em produtividade.

## Observacoes

- Se nenhum parametro for informado, o projeto tenta carregar a configuracao salva anteriormente.
- O sistema trabalha com uma unica configuracao ativa por vez.
- O comportamento de inicio automatico depende da configuracao registrada com `--config`.

## Resumo

SwaggerLoader e uma ferramenta de automacao para acesso rapido ao Swagger, feita para economizar tempo e manter o foco do desenvolvedor naquilo que importa: construir e validar APIs com menos friccao.
