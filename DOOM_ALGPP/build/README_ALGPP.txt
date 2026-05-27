DoomALG++ Runtime
=================

Esta pasta contem a versao adicional do trabalho. A versao oficial
continua em DOOM_ALG/doom.alg e nao depende deste runtime.

O jogo fica descrito em arquivos .algpp. O Python apenas interpreta,
captura teclado sem ENTER e renderiza o terminal com cores, HUD,
sprites ASCII e raycasting 2.5D.

Na PP10.6, o raycasting usa resolucao textual alta por padrao
(160x45) e faz fallback para 120x36 ou 80x24 quando o terminal
reporta pouco espaco. As paredes usam contraste por distancia, o
chao/teto ficaram mais discretos e os sprites continuam vindo de
scripts/sprites.algpp.


Como rodar
----------

Na pasta DOOM_ALGPP/build:

    python -m pip install -r requirements.txt
    python main.py


Menu
----

    1 - Jogar
    2 - Modo demonstracao
    3 - Creditos
    4 - Sair

Use a opcao 2 para apresentar ao professor. O modo demonstracao da
mais vida, mais municao, todas as armas mais cedo, mira mais
tolerante e inimigos menos agressivos. O modo normal fica na opcao 1.


Controles
---------

    W   andar para frente
    S   recuar
    A   girar para a esquerda
    D   girar para a direita
    F   atirar
    R   recarregar
    Z   arma anterior
    X   proxima arma
    Q   sair da partida


Campanha
--------

1. Corredor Inicial
   Tutorial de movimento, mira e tiro. Poucos inimigos, kit, municao
   e saida simples.

2. Arsenal Esquecido
   Introduz chave e W. A chave libera a saida; W libera a shotgun.

3. Camara dos Pilares
   Sala com cobertura. W libera rifle. Mistura GRUNT, BRUTE e SPITTER.

4. Labirinto de Aco
   Chave obrigatoria, W libera cannon e aparecem inimigos mais fortes.

5. Nucleo Final
   Arena do OVERLORD. O boss bloqueia a saida ate ser derrotado.


Progressao
----------

    pistola   inicial
    shotgun   fase 2
    rifle     fase 3
    cannon    fase 4, util contra o boss

O item W usa o campo arma_coletavel declarado em cada fase.


Empacotamento PP11
------------------

Ainda nao gerar doom.exe na PP10.6. Para a PP11, rode:

    build_exe.bat

O script usa PyInstaller, inclui scripts/ e docs/ como dados e gera:

    DOOM_ALGPP/doom.exe

Artefatos temporarios do PyInstaller ficam em build_pyinstaller/.
