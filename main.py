import pygame
from pieces import Piece
from board import Board

# 기본 설정
pygame.init()
screen_width = 1200
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('test')

font = pygame.font.SysFont(None, 30)

# 색상 팔레트  (흰 - 검)
board_colors = {
    'yellow': ((247, 245, 222), (212, 193, 11)),
    'green': ((235, 236, 208), (115, 149, 82))
}
board_color = board_colors['yellow']
BACKGROUND_BLACK = (27, 27, 25)


# 보드
board = Board()
pcs = Piece.getPieceGroup(board.board)
running = True


screen.fill(BACKGROUND_BLACK)

screen.blit(font.render('4MAK CHESS', True, board_color[0]), (80, 50))

# 보드 작성
pygame.draw.rect(screen, board_color[0], (80, 80, 640, 640), width=0)
isDark = False
for i in range(80, 641, 80):
    for j in range(80, 641, 80):
        if isDark:
            pygame.draw.rect(screen, board_color[1], (i, j, 80, 80), width=0)
        isDark = not isDark
    isDark = not isDark
# 파일/랭크 표시
for i in range(8, 0, -1):
    screen.blit(font.render(f'{i}', True, board_color[(i + 1) % 2]), (83, (9 - i) * 80 + 3))
for i in range(8):
    screen.blit(font.render(f'{chr(i + 97)}', True, board_color[i % 2]), ((i + 1) * 80 + 67, 697))

while running:
    # 이벤트 입력
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for pc in pcs:
                    # 기물 클릭 이벤트
                    if pc.is_clicked(event.pos):
                        print(pc.type)


    # 피스 업데이트
    for pc in pcs:
        pc.draw(screen)
    pygame.display.update()

pygame.quit()