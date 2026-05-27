ROADMAP ATUALIZADO — DOOMALG + DOOMALG++

============================================================
0. PRINCIPIO DO PROJETO
============================================================

O projeto tem duas versões.

VERSAO OFICIAL:
DOOM_ALG/doom.alg

Essa é a entrega principal da disciplina.
Roda no VisuALG 3 com F9.
Nao deve ser alterada, salvo correção crítica.

VERSAO EXTRA:
DOOM_ALGPP/

Essa é uma extensão demonstrativa.
O jogo continua descrito em Portugol++ nos arquivos .algpp.
Python atua como runtime, interpretador e renderizador.

A versão DoomALG++ nao substitui o doom.alg.
Ela serve para mostrar uma evolução técnica com:
- cores;
- input sem Enter;
- threads;
- raycasting 2.5D;
- sprites maiores;
- terminal próprio;
- doom.exe no final.

============================================================
1. ESTRUTURA FINAL
============================================================

DOOM_TRABALHO_FACULDADE/
│
├── README.md
│
├── DOOM_ALG/
│   ├── doom.alg
│   ├── README_DOOMALG.txt
│   ├── EXPLICACAO_TECNICA.txt
│   ├── ROTEIRO_APRESENTACAO.txt
│   ├── POSSIVEIS_DUVIDAS.txt
│   └── roadmap.md
│
└── DOOM_ALGPP/
    ├── doom.exe
    └── build/
        ├── main.py
        ├── build_exe.bat
        ├── requirements.txt
        ├── README_ALGPP.txt
        │
        ├── runtime/
        │   ├── terminal.py
        │   ├── input_thread.py
        │   ├── renderer.py
        │   ├── renderer_raycast.py
        │   ├── parser.py
        │   ├── interpreter.py
        │   ├── game_state.py
        │   ├── gameplay.py
        │   ├── ai.py
        │   ├── colors.py
        │   ├── telas.py
        │   └── audio_stub.py
        │
        ├── scripts/
        │   ├── doom.algpp
        │   ├── fases.algpp
        │   ├── armas.algpp
        │   ├── inimigos.algpp
        │   ├── bosses.algpp
        │   └── sprites.algpp
        │
        └── docs/
            ├── EXPLICACAO_ALGPP.txt
            └── SINTAXE_ALGPP.txt

============================================================
2. STATUS DO DOOM_ALG
============================================================

Status:
Finalizado.

Nao mexer mais no doom.alg.

Funcionalidades:
- menu;
- modo normal;
- modo apresentação;
- ajuda;
- créditos;
- 5 fases;
- armas;
- inimigos;
- boss;
- itens;
- chave;
- saída;
- comandos compostos;
- vitória;
- derrota.

============================================================
3. STATUS DO DOOM_ALGPP
============================================================

PP0 — Base do runtime
Status: concluida.

PP1 — Terminal com cores
Status: concluida parcialmente.

PP2 — Input sem Enter
Status: concluida.

PP3 — Threads / loop separado
Status: concluida parcialmente.

PP4 — Parser Portugol++
Status: concluida parcialmente.

PP5 — Mapa e movimento
Status: concluida.

PP6.5 — Raycasting 2.5D
Status: concluida, mas ainda precisa rework visual.

PP7 — Armas, tiro e itens
Status: concluida, mas sprites e feedback ainda precisam melhorar.

PP8 — Inimigos e boss dinamicos
Status: concluida, mas IA e dificuldade ainda precisam polimento.

PP8.1 — Progressao por X
Status: concluida.

PP9 — HUD, telas e sprites grandes
Status: concluida parcialmente.

PP9.5 — Polimento visual e jogabilidade
Status: concluida parcialmente.

PP9.6 — Mira, cores e rework FPS
Status: concluida parcialmente.

PP9.7 — Modo demonstracao e jogabilidade
Status: concluida parcialmente.

PP10 — Campanha completa
Status: concluida.

PP10.5 — Balanceamento final
Status: concluida parcialmente.

Problema atual:
O jogo funciona, mas ainda nao esta bonito, confortavel e apresentavel o suficiente.
Antes do build, precisa melhorar a tela, os sprites, o raycasting, a mira e a leitura visual.

============================================================
4. NOVA FASE OBRIGATORIA ANTES DO BUILD
============================================================

PP10.6 — ALTA RESOLUCAO ASCII, RAYCAST REWORK E DIRECAO DE ARTE

Objetivo:
Refazer a apresentação visual do DoomALG++ antes de gerar doom.exe.

Motivo:
O jogo ainda está feio, difícil de mirar e visualmente fraco.
Não adianta empacotar antes de resolver isso.

Essa fase deve melhorar:

1. Resolucao textual
- aumentar largura e altura do framebuffer;
- usar melhor a tela do terminal;
- permitir modo grande para 1920x1080;
- criar fallback se terminal for menor.

2. Raycasting
- paredes mais bonitas;
- profundidade mais clara;
- teto e chão mais limpos;
- corredores mais legíveis;
- salas mais legíveis;
- sprites sem atravessar parede;
- objetos visíveis de longe;
- melhor escala por distância.

3. Armas
- pistola reconhecível;
- shotgun reconhecível;
- rifle reconhecível;
- cannon reconhecível;
- todas apontadas para frente;
- animação simples de tiro;
- animação simples de recarga;
- sprite sem munição.

4. Itens
- kit de vida reconhecível;
- munição reconhecível;
- chave reconhecível;
- arma coletável reconhecível;
- saída/porta reconhecível.

5. Monstros
- GRUNT básico;
- BRUTE pesado;
- STALKER rápido;
- SPITTER de ataque à distância;
- SENTINEL guarda;
- OVERLORD boss grande.

6. Portas e saída
- porta/saída precisa parecer saída;
- X sozinho é fraco visualmente;
- criar sprite/portal/porta para saída;
- saída bloqueada e liberada devem ser visualmente diferentes.

7. Mapa
- mapas precisam favorecer raycast;
- paredes devem criar profundidade;
- evitar labirinto confuso;
- primeira fase precisa ser ótima para demonstrar;
- boss arena precisa ser clara.

8. Jogabilidade
- mira mais fácil;
- rotação mais confortável;
- movimento sem travar;
- inimigos menos injustos;
- ataque dos monstros mais claro;
- boss forte, mas vencível;
- modo demonstração realmente seguro.

9. HUD
- menos poluído;
- mais bonito;
- vida clara;
- munição clara;
- arma clara;
- objetivo claro;
- alvo na mira claro;
- boss HP claro.

10. Arquitetura
- dados continuam nos .algpp;
- sprites continuam em scripts/sprites.algpp;
- Python continua runtime;
- não hardcodar tudo no Python;
- não mexer em DOOM_ALG;
- não alterar doom.alg;
- não empacotar doom.exe ainda.

Critério de sucesso:
Rodando python main.py, o jogo precisa parecer um FPS terminal apresentável, não apenas um teste funcional.

============================================================
5. FASES FUTURAS APOS PP10.6
============================================================

PP10.7 — TESTE HUMANO REAL E AJUSTES FINOS

Objetivo:
Testar com teclado real no computador de apresentação.

Verificar:
- mira;
- rotação;
- movimento;
- dificuldade;
- boss;
- progressão;
- vitória;
- modo demonstração.

PP11 — EMPACOTAR doom.exe

Objetivo:
Gerar DOOM_ALGPP/doom.exe com PyInstaller.

Só iniciar depois que PP10.6 e PP10.7 estiverem boas.

PP11.5 — TESTE DO EXECUTAVEL

Objetivo:
Rodar doom.exe fora do ambiente Python.

Verificar:
- abre por duplo clique;
- scripts .algpp foram incluídos;
- cores funcionam;
- input sem Enter funciona;
- fecha corretamente.

PP12 — DOCUMENTACAO FINAL DO ALGPP

Atualizar:
- README_ALGPP.txt;
- SINTAXE_ALGPP.txt;
- EXPLICACAO_ALGPP.txt;
- README.md da raiz, se necessário.

PP13 — APRESENTACAO FINAL

Ordem:
1. Mostrar DOOM_ALG/doom.alg no VisuALG.
2. Explicar que é a entrega oficial.
3. Rodar modo apresentação.
4. Mostrar DOOM_ALGPP como adicional.
5. Explicar Portugol++.
6. Mostrar raycasting, cores e input sem Enter.
7. Encerrar reforçando que a versão oficial é o doom.alg.

============================================================
6. REGRA FINAL
============================================================

Nao gerar doom.exe enquanto o jogo ainda estiver feio.

Nao expandir mais conteúdo enquanto o FPS estiver ruim.

Nao mexer no doom.alg.

Agora o foco é:
visual,
jogabilidade,
raycasting,
sprites,
mapa,
mira,
leitura visual.