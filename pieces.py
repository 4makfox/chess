import pygame
from board import Board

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
        self.color = True if type[0] == 'w' else False
        self.image = pygame.image.load(f'assets/{type}.png').convert_alpha()
        self.file = f
        self.rank = r
        self.rect = self.image.get_rect(topleft=(f * 80, (9 - r) * 80))

    def isClicked(self, pos):
        return self.rect.collidepoint(pos)

    def onClicked(self, board):
        board.selectedFile = self.file
        board.selectedRank = self.rank
        moves = board.getMoves(self.file, self.rank)
        return Indicater.getIndicatorGroup(moves)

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



class Indicater(pygame.sprite.Sprite):
    image = pygame.Surface((80, 80), pygame.SRCALPHA)
    pygame.draw.circle(image, (30, 30, 30, 80), (40, 40), 12)
    
    def __init__(self, file, rank):
        super().__init__()
        self.file = file
        self.rank = rank
        self.image = Indicater.image
        self.rect = self.image.get_rect(topleft=(file * 80, (9 - rank) * 80))

    def isClicked(self, pos):
        return self.rect.collidepoint(pos)

    def onClicked(self, board):
        board.makeMove(self.file, self.rank)
        print(self.file, self.rank)

    @staticmethod
    def getIndicatorGroup(coords=[]):
        indicators = pygame.sprite.Group()
        for file, rank in coords:
            indicators.add(Indicater(file, rank))
        return indicators


    