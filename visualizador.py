import pygame
from grid import LIVRE, OBSTACULO, RISCO, RECURSO, BASE

TAMANHO_CELULA = 56
LARGURA_PAINEL = 220
DELAY_MS = 150

COR = {
    LIVRE: (255, 255, 255),
    OBSTACULO: (30, 30, 30),
    RISCO: (255, 160, 0),
    RECURSO: (50, 200, 80),
    BASE: (60, 120, 220),
}
COR_DRONE = (220, 40, 40)
COR_CAMINHO = (255, 230, 80)
COR_FUNDO = (20, 20, 20)
COR_TEXTO = (240, 240, 240)
COR_PAINEL = (35, 35, 35)


class Visualizador:
    def __init__(self, grid, base, recursos):
        self.grid = grid
        self.base = base
        self.recursos_originais = set(recursos)

        largura = grid.colunas * TAMANHO_CELULA + LARGURA_PAINEL
        altura = grid.linhas * TAMANHO_CELULA

        pygame.init()
        self.tela = pygame.display.set_mode((largura, altura))
        pygame.display.set_caption("Drone — Planejador de Missões")
        self.clock = pygame.time.Clock()
        self.fonte = pygame.font.SysFont("monospace", 15)
        self.fonte_t = pygame.font.SysFont("monospace", 13)

    def _desenha_grid(self, caminho_atual, pos_drone, recursos_restantes):
        caminho_set = set(caminho_atual)
        for r in range(self.grid.linhas):
            for c in range(self.grid.colunas):
                pos = (r, c)
                tipo = self.grid.celula(pos)
                x = c * TAMANHO_CELULA
                y = r * TAMANHO_CELULA
                rect = pygame.Rect(x, y, TAMANHO_CELULA, TAMANHO_CELULA)

                if pos in caminho_set:
                    cor = COR_CAMINHO
                elif pos in recursos_restantes:
                    cor = COR[RECURSO]
                else:
                    cor = COR[tipo]

                pygame.draw.rect(self.tela, cor, rect)
                pygame.draw.rect(self.tela, (80, 80, 80), rect, 1)

        # drone
        dr, dc = pos_drone
        cx = dc * TAMANHO_CELULA + TAMANHO_CELULA // 2
        cy = dr * TAMANHO_CELULA + TAMANHO_CELULA // 2
        pygame.draw.circle(self.tela, COR_DRONE, (cx, cy), TAMANHO_CELULA // 3)

    def _desenha_painel(self, energia, coletados, missao_num, total_missoes):
        x0 = self.grid.colunas * TAMANHO_CELULA
        largura = LARGURA_PAINEL
        altura = self.grid.linhas * TAMANHO_CELULA
        pygame.draw.rect(self.tela, COR_PAINEL, (x0, 0, largura, altura))

        linhas = [
            "=== DRONE ===",
            "",
            f"Energia: {energia}",
            "",
            f"Missao: {missao_num}/{total_missoes}",
            "",
            "Recursos coletados:",
        ]
        for pos in coletados:
            linhas.append(f"  ({pos[0]},{pos[1]})")

        linhas += [
            "",
            "--- LEGENDA ---",
            "[] Base",
            "[] Livre",
            "[] Obstaculo",
            "[] Risco (x3)",
            "[] Recurso",
            "[] Drone",
            "[] Caminho",
        ]
        cores_legenda = [
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            COR[BASE],
            COR[LIVRE],
            COR[OBSTACULO],
            COR[RISCO],
            COR[RECURSO],
            COR_DRONE,
            COR_CAMINHO,
        ]

        y = 10
        ci = 0
        for i, linha in enumerate(linhas):
            surf = self.fonte_t.render(linha, True, COR_TEXTO)
            self.tela.blit(surf, (x0 + 10, y))
            y += 20
            if linha.startswith("[]") and ci < len(cores_legenda):
                pygame.draw.rect(
                    self.tela,
                    cores_legenda[7 + ci],
                    (x0 + 10, y - 17, 12, 12),
                )
                ci += 1

    def _renderiza(self, caminho, pos_drone, energia, coletados, missao_num, total):
        self.tela.fill(COR_FUNDO)
        recursos_restantes = self.recursos_originais - set(coletados)
        self._desenha_grid(caminho, pos_drone, recursos_restantes)
        self._desenha_painel(energia, coletados, missao_num, total)
        pygame.display.flip()

    def _verifica_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return False
        return True

    def rodar(self, missoes, energia_inicial):
        energia = energia_inicial
        coletados = []
        total = len(missoes)
        grid = self.grid

        rodando = True
        for num, (caminho_ida, caminho_volta) in enumerate(missoes, start=1):
            if not rodando:
                break

            caminho_completo = caminho_ida + caminho_volta[1:]

            for i, pos in enumerate(caminho_completo):
                if not rodando:
                    break

                rodando = self._verifica_eventos()

                # atualiza energia ao sair de cada passo (exceto posição inicial)
                if i > 0:
                    energia -= grid.custo(pos)

                # chegou no recurso (fim da ida)
                if i == len(caminho_ida) - 1:
                    if pos not in coletados:
                        coletados.append(pos)

                # caminho visível: resto do trajeto
                trecho = caminho_completo[i:]
                self._renderiza(trecho, pos, energia, coletados, num, total)
                pygame.time.delay(DELAY_MS)
                self.clock.tick(60)

        # tela final
        while rodando:
            rodando = self._verifica_eventos()
            self._renderiza([], self.base, energia, coletados, total, total)
            self.clock.tick(30)

        pygame.quit()
