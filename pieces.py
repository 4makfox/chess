import pygame

class Piece(pygame.sprite.Sprite):
    typeMatch = {
        1: 'wp',
        2: 'wb',
        3: 'wn',
        4: 'wr',
        5: 'wq',
        6: 'wk',
        -1: 'bp',
        -2: 'bb',
        -3: 'bn',
        -4: 'br',
        -5: 'bq',
        -6: 'bk',
    }
    
    def __init__(self, type, f, r):
        super().__init__()
        self.type = type
        self.image = pygame.image.load(f'assets/{type}.png').convert_alpha()
        self.rect = self.image.get_rect(topleft=(f * 80, (9 - r) * 80))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


    def draw(self, screen):
        screen.blit(self.image, self.rect)

    @staticmethod
    def getPieceGroup(board):
        pcs = pygame.sprite.Group()
        modi_board = [board[p] for p in range(len(board)) if board[p] != 8]
        
        for r in range(8):
            for f in range(8):
                pc = modi_board[r * 8 + f]
                if pc % 7 != 0:
                    pcs.add(Piece(Piece.typeMatch[pc], f + 1, 8 - r))

        return pcs

    