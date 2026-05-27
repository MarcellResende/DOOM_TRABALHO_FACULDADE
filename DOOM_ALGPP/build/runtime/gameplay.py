"""
runtime/gameplay.py
Operacoes de domino do jogo: andar, atirar, recarregar, trocar de
arma e coletar itens. Esses metodos modificam o GameState e
respeitam os dados declarados nos arquivos .algpp (armas, inimigos,
bosses, fases).

main.py so chama estas funcoes a partir das teclas pressionadas.

No modo "mapa" (renderer 2D), W/A/S/D movem o jogador em quatro
direcoes cardinais.

No modo "raycast", W/S avancam ou recuam na direcao em que o
jogador esta olhando, e A/D giram o angulo do jogador. As
funcoes andar_raycast(), virar_esq() e virar_dir() implementam
esse comportamento.
"""

import math


_DELTAS = {
    "norte": (0, -1),
    "sul":   (0, 1),
    "leste": (1, 0),
    "oeste": (-1, 0),
}

_TECLA_PARA_DIR = {
    "w": "norte",
    "s": "sul",
    "a": "oeste",
    "d": "leste",
}


def _delta_da_direcao(direcao):
    return _DELTAS.get(direcao, (0, 0))


def _delta_do_angulo(angulo_graus):
    """Vetor (dx, dy) unitario para um angulo em graus."""
    a = math.radians(angulo_graus)
    return (math.cos(a), math.sin(a))


def _coord_celula(valor):
    return int(valor + 0.5)


def _ativar_flash(st, nome, frames):
    if hasattr(st, nome):
        setattr(st, nome, max(getattr(st, nome), frames))


def _dentro_do_mapa(fase, x, y):
    if fase is None or not fase.mapa:
        return False
    if y < 1 or y > len(fase.mapa):
        return False
    linha = fase.mapa[y - 1]
    if x < 1 or x > len(linha):
        return False
    return True


def _celula(fase, x, y):
    return fase.mapa[y - 1][x - 1]


def _set_celula(fase, x, y, ch):
    fase.mapa[y - 1][x - 1] = ch


def _bloqueio_raycast(st, fase, x, y):
    """Retorna None se a posicao pode ser ocupada, ou o motivo."""
    raio = 0.16
    pontos = ((0.0, 0.0), (raio, 0.0), (-raio, 0.0),
              (0.0, raio), (0.0, -raio))
    motivo_entidade = None
    for ox, oy in pontos:
        cell_x = _coord_celula(x + ox)
        cell_y = _coord_celula(y + oy)
        if not _dentro_do_mapa(fase, cell_x, cell_y):
            return "limite"
        ch = _celula(fase, cell_x, cell_y)
        if ch == "#":
            return "parede"
        if st.inimigo_em(cell_x, cell_y) is not None:
            motivo_entidade = "inimigo"
        if st.boss_em(cell_x, cell_y) is not None:
            motivo_entidade = "boss"
    if motivo_entidade:
        return motivo_entidade
    return None


def _mensagem_bloqueio(st, motivo):
    if motivo == "limite":
        st.mensagem = "Limite do mapa"
    elif motivo == "inimigo":
        st.mensagem = "Inimigo bloqueando o caminho"
    elif motivo == "boss":
        st.mensagem = "Boss bloqueando o caminho"
    else:
        st.mensagem = "Parede muito perto"


def _mensagem_saida_bloqueada(st):
    motivo = st.motivo_saida_bloqueada()
    if motivo == "chave":
        return "PEGUE A CHAVE"
    if motivo == "boss":
        return "DERROTE O BOSS"
    return "SAIDA BLOQUEADA"


def _normalizar_delta_graus(delta):
    while delta > 180.0:
        delta -= 360.0
    while delta < -180.0:
        delta += 360.0
    return delta


def _linha_tiro_livre(fase, ox, oy, tx, ty, distancia_alvo):
    """Confere se ha parede entre o jogador e o alvo."""
    angulo = math.atan2(ty - oy, tx - ox)
    dx = math.cos(angulo)
    dy = math.sin(angulo)
    x = ox
    y = oy
    dist = 0.0
    passo = 0.08
    limite = max(0.0, distancia_alvo - 0.35)
    while dist < limite:
        x += dx * passo
        y += dy * passo
        dist += passo
        cx = _coord_celula(x)
        cy = _coord_celula(y)
        if not _dentro_do_mapa(fase, cx, cy):
            return False
        if _celula(fase, cx, cy) == "#":
            return False
    return True


def _parede_na_linha_tiro(st, alcance):
    fase = st.fase_atual
    dxu, dyu = _delta_do_angulo(st.jogador.angulo)
    x = st.jogador.x
    y = st.jogador.y
    dist = 0.0
    while dist < alcance:
        x += dxu * 0.1
        y += dyu * 0.1
        dist += 0.1
        cx = _coord_celula(x)
        cy = _coord_celula(y)
        if not _dentro_do_mapa(fase, cx, cy):
            return False
        if _celula(fase, cx, cy) == "#":
            return True
    return False


def alvo_na_mira(st, alcance=None, tolerancia=None):
    """Retorna (alvo, eh_boss, distancia, delta_graus) se a mira
    estiver sobre um alvo visivel dentro de um cone estreito."""
    fase = st.fase_atual
    if fase is None:
        return None
    alcance = alcance if alcance is not None else st.distancia_visao
    tolerancia_base = (
        tolerancia if tolerancia is not None
        else getattr(st, "tolerancia_mira", 5.0)
    )
    if getattr(st, "modo_demonstracao", False) and tolerancia is None:
        tolerancia_base = max(tolerancia_base, st.tolerancia_mira_demo)
    candidatos = []
    entidades = [(ini, False) for ini in fase.inimigos_instancia if ini.vivo]
    bi = fase.boss_instancia
    if bi is not None and bi.vivo:
        entidades.append((bi, True))
    for alvo, eh_boss in entidades:
        dx = alvo.x - st.jogador.x
        dy = alvo.y - st.jogador.y
        dist = math.hypot(dx, dy)
        if dist < 0.15 or dist > alcance:
            continue
        ang = math.degrees(math.atan2(dy, dx))
        delta = _normalizar_delta_graus(ang - st.jogador.angulo)
        bonus_tamanho = min(6.0, 4.2 / max(0.7, dist))
        if eh_boss:
            bonus_tamanho += 3.0
        if getattr(st, "modo_demonstracao", False):
            bonus_tamanho += 2.5
        limite = tolerancia_base + bonus_tamanho
        if abs(delta) > limite:
            continue
        if not _linha_tiro_livre(
            fase, st.jogador.x, st.jogador.y, alvo.x, alvo.y, dist
        ):
            continue
        candidatos.append((dist, abs(delta), alvo, eh_boss, delta))
    if not candidatos:
        return None
    candidatos.sort(key=lambda item: (item[0], item[1]))
    dist, _, alvo, eh_boss, delta = candidatos[0]
    return alvo, eh_boss, dist, delta


def _coletar_item(st, ch, x, y):
    """Aplica o efeito do item naquela celula. Retorna o nome curto."""
    fase = st.fase_atual
    if ch == "K":
        ganho = max(1, st.jogador.vida_max // 4)
        st.jogador.vida = min(
            st.jogador.vida_max, st.jogador.vida + ganho
        )
        _set_celula(fase, x, y, ".")
        st.mensagem = "KIT +" + str(ganho)
        _ativar_flash(st, "flash_item_frames", 10)
        return "kit"
    if ch == "A":
        arma = st.arma_atual()
        ganho = 0
        if arma is not None:
            cap = st.ammo_max_arma(arma.codigo)
            pacote = max(1, cap // 2)
            atual = st.jogador.ammo.get(arma.codigo, 0)
            novo = min(cap, atual + pacote)
            ganho = novo - atual
            st.jogador.ammo[arma.codigo] = novo
        _set_celula(fase, x, y, ".")
        st.mensagem = "MUNICAO +" + str(ganho)
        _ativar_flash(st, "flash_item_frames", 10)
        return "ammo"
    if ch == "C":
        st.jogador.tem_chave = True
        _set_celula(fase, x, y, ".")
        st.mensagem = "CHAVE COLETADA"
        _ativar_flash(st, "flash_item_frames", 10)
        return "chave"
    if ch == "W":
        _set_celula(fase, x, y, ".")
        _liberar_proxima_arma(st)
        return "arma"
    return None


def _liberar_proxima_arma(st):
    """Libera a proxima arma da ordem padrao ainda nao desbloqueada
    e ja enche a municao dela."""
    fase = st.fase_atual
    configurada = getattr(fase, "arma_coletavel", "") if fase else ""
    if configurada and configurada in st.armas:
        arma = st.armas[configurada]
        st.jogador.arsenal.add(configurada)
        st.jogador.arma = configurada
        st.jogador.ammo[configurada] = st.ammo_max_arma(configurada)
        st.mensagem = "ARMA: " + arma.nome
        _ativar_flash(st, "flash_item_frames", 12)
        return
    ordem = ["pistola", "shotgun", "rifle", "cannon"]
    for codigo in ordem:
        if codigo in st.armas and codigo not in st.jogador.arsenal:
            st.jogador.arsenal.add(codigo)
            arma = st.armas[codigo]
            st.jogador.ammo[codigo] = st.ammo_max_arma(codigo)
            st.jogador.arma = codigo
            st.mensagem = "ARMA: " + arma.nome
            _ativar_flash(st, "flash_item_frames", 12)
            return
    st.mensagem = "ARSENAL COMPLETO"
    _ativar_flash(st, "flash_item_frames", 10)


def andar(st, tecla):
    """Movimenta o jogador na direcao indicada pela tecla W/A/S/D
    (modo 2D). Retorna True se houve alguma acao."""
    fase = st.fase_atual
    if fase is None:
        return False
    direcao = _TECLA_PARA_DIR.get(tecla.lower())
    if direcao is None:
        return False
    st.jogador.aplicar_direcao(direcao)
    dx, dy = _delta_da_direcao(direcao)
    nx = int(round(st.jogador.x)) + dx
    ny = int(round(st.jogador.y)) + dy
    if not _dentro_do_mapa(fase, nx, ny):
        st.mensagem = "Limite do mapa"
        return True
    ch = _celula(fase, nx, ny)
    if ch == "#":
        st.mensagem = "Parede a frente"
        return True
    if st.inimigo_em(nx, ny) is not None:
        st.mensagem = "Inimigo bloqueando o caminho"
        return True
    if st.boss_em(nx, ny) is not None:
        st.mensagem = "Boss bloqueando o caminho"
        return True
    old_x = st.jogador.x
    old_y = st.jogador.y
    st.jogador.x = float(nx)
    st.jogador.y = float(ny)
    if ch == "X":
        if st.saida_liberada():
            st.mensagem = "Saida liberada: fase concluida"
            fase.concluida = True
        else:
            st.jogador.x = old_x
            st.jogador.y = old_y
            st.mensagem = _mensagem_saida_bloqueada(st)
            _ativar_flash(st, "flash_aviso_frames", 10)
        return True
    coletou = _coletar_item(st, ch, nx, ny)
    if coletou is None:
        st.mensagem = "Andou para " + direcao
    return True


def andar_raycast(st, tecla):
    """Movimenta o jogador para frente/tras na direcao do angulo
    atual (modo raycast)."""
    fase = st.fase_atual
    if fase is None:
        return False
    t = tecla.lower()
    if t == "w":
        sentido = 1.0
    elif t == "s":
        sentido = -1.0
    else:
        return False
    passo = min(0.34, max(0.18, st.passo_movimento))
    dxu, dyu = _delta_do_angulo(st.jogador.angulo)
    nx = st.jogador.x + dxu * passo * sentido
    ny = st.jogador.y + dyu * passo * sentido
    motivo = _bloqueio_raycast(st, fase, nx, ny)
    if motivo is not None:
        motivo_x = _bloqueio_raycast(st, fase, nx, st.jogador.y)
        motivo_y = _bloqueio_raycast(st, fase, st.jogador.x, ny)
        if motivo_x is None:
            ny = st.jogador.y
        elif motivo_y is None:
            nx = st.jogador.x
        else:
            _mensagem_bloqueio(st, motivo)
            return True
    cell_x = _coord_celula(nx)
    cell_y = _coord_celula(ny)
    ch = _celula(fase, cell_x, cell_y)
    cell_x_ant = st.jogador.cell_x()
    cell_y_ant = st.jogador.cell_y()
    old_x = st.jogador.x
    old_y = st.jogador.y
    st.jogador.x = nx
    st.jogador.y = ny
    if (cell_x, cell_y) == (cell_x_ant, cell_y_ant):
        if sentido > 0:
            st.mensagem = "AVANCANDO"
        else:
            st.mensagem = "RECUANDO"
        return True
    if ch == "X":
        if st.saida_liberada():
            st.mensagem = "Saida liberada: fase concluida"
            fase.concluida = True
        else:
            st.jogador.x = old_x
            st.jogador.y = old_y
            st.mensagem = _mensagem_saida_bloqueada(st)
            _ativar_flash(st, "flash_aviso_frames", 10)
        return True
    coletou = _coletar_item(st, ch, cell_x, cell_y)
    if coletou is None:
        if sentido > 0:
            st.mensagem = "AVANCOU"
        else:
            st.mensagem = "RECUOU"
    return True


def virar_esq(st):
    """Gira o angulo do jogador para a esquerda (modo raycast)."""
    passo = min(8.0, max(4.0, st.passo_rotacao or st.sensibilidade_padrao))
    novo = (st.jogador.angulo - passo) % 360.0
    st.jogador.aplicar_angulo(novo)
    st.mensagem = "MIRA " + st.jogador.direcao.upper()
    return True


def virar_dir(st):
    """Gira o angulo do jogador para a direita (modo raycast)."""
    passo = min(8.0, max(4.0, st.passo_rotacao or st.sensibilidade_padrao))
    novo = (st.jogador.angulo + passo) % 360.0
    st.jogador.aplicar_angulo(novo)
    st.mensagem = "MIRA " + st.jogador.direcao.upper()
    return True


def _aplicar_dano_tiro_alvo(st, arma, alvo, eh_boss):
    """Helper compartilhado para aplicar dano em uma instancia."""
    alvo.vida -= arma.dano
    _ativar_flash(st, "flash_hit_frames", 6)
    if alvo.vida <= 0:
        alvo.vivo = False
        if eh_boss:
            st.mensagem = "BOSS DERROTADO"
            _ativar_flash(st, "flash_hit_frames", 14)
            tipo_b = st.bosses.get(alvo.codigo)
            if tipo_b is not None and tipo_b.bloqueia_saida:
                st.vitoria = True
        else:
            st.mensagem = "INIMIGO DERROTADO"
            _ativar_flash(st, "flash_hit_frames", 10)
    else:
        if eh_boss:
            st.mensagem = "BOSS ATINGIDO"
        else:
            st.mensagem = "INIMIGO ATINGIDO"


def _atirar_cardinal(st, arma):
    """Tiro em uma das quatro direcoes cardinais (modo 2D)."""
    fase = st.fase_atual
    dx, dy = _delta_da_direcao(st.jogador.direcao)
    px = st.jogador.cell_x()
    py = st.jogador.cell_y()
    alcance = max(1, arma.alcance)
    st.mensagem = "TIROU E ERROU"
    for passo_idx in range(1, alcance + 1):
        tx = px + dx * passo_idx
        ty = py + dy * passo_idx
        if not _dentro_do_mapa(fase, tx, ty):
            return
        if _celula(fase, tx, ty) == "#":
            st.mensagem = "PAREDE"
            return
        boss = st.boss_em(tx, ty)
        if boss is not None:
            _aplicar_dano_tiro_alvo(st, arma, boss, eh_boss=True)
            return
        ini = st.inimigo_em(tx, ty)
        if ini is not None:
            _aplicar_dano_tiro_alvo(st, arma, ini, eh_boss=False)
            return


def _atirar_raycast(st, arma):
    """Tiro por cone estreito na direcao da mira (modo raycast)."""
    alcance = max(1, arma.alcance)
    alvo = alvo_na_mira(st, alcance=alcance)
    if alvo is not None:
        entidade, eh_boss, _, _ = alvo
        _aplicar_dano_tiro_alvo(st, arma, entidade, eh_boss=eh_boss)
        return
    if _parede_na_linha_tiro(st, alcance):
        st.mensagem = "PAREDE"
    else:
        st.mensagem = "TIROU E ERROU"
        _ativar_flash(st, "flash_miss_frames", 8)


def atirar(st):
    """Dispara a arma equipada. Em modo raycast usa o angulo,
    em modo 2D usa a direcao cardinal."""
    fase = st.fase_atual
    if fase is None:
        return False
    arma = st.arma_atual()
    if arma is None:
        st.mensagem = "SEM ARMA"
        return True
    ammo = st.jogador.ammo.get(arma.codigo, 0)
    if ammo <= 0:
        st.mensagem = "SEM MUNICAO"
        _ativar_flash(st, "flash_aviso_frames", 10)
        return True
    st.jogador.ammo[arma.codigo] = ammo - 1
    _ativar_flash(st, "flash_tiro_frames", 4)
    if st.modo_renderizacao == "raycast":
        _atirar_raycast(st, arma)
    else:
        _atirar_cardinal(st, arma)
    return True


def recarregar(st):
    """Recarrega a arma atual ate o maximo."""
    arma = st.arma_atual()
    if arma is None:
        st.mensagem = "SEM ARMA"
        return True
    atual = st.jogador.ammo.get(arma.codigo, 0)
    cap = st.ammo_max_arma(arma.codigo)
    if atual >= cap:
        st.mensagem = "MUNICAO CHEIA"
        return True
    st.jogador.ammo[arma.codigo] = cap
    st.mensagem = "RECARREGANDO"
    _ativar_flash(st, "flash_recarga_frames", 10)
    return True


def _ordem_arsenal(st):
    """Lista de codigos do arsenal em ordem fixa."""
    ordem = ["pistola", "shotgun", "rifle", "cannon"]
    return [c for c in ordem if c in st.jogador.arsenal]


def _trocar_arma(st, passo):
    arsenal = _ordem_arsenal(st)
    if not arsenal:
        st.mensagem = "Sem armas"
        return True
    if st.jogador.arma not in arsenal:
        st.jogador.arma = arsenal[0]
        st.mensagem = "Arma equipada: " + st.armas[st.jogador.arma].nome
        return True
    if len(arsenal) == 1:
        st.mensagem = "Apenas uma arma"
        return True
    idx = arsenal.index(st.jogador.arma)
    novo = (idx + passo) % len(arsenal)
    st.jogador.arma = arsenal[novo]
    st.mensagem = "Arma equipada: " + st.armas[st.jogador.arma].nome
    return True


def proxima_arma(st):
    return _trocar_arma(st, 1)


def arma_anterior(st):
    return _trocar_arma(st, -1)


def sair(st):
    st.rodando = False
    st.mensagem = "Saindo..."
    return False
