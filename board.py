# +: 백 -: 흑
# 0: 빈 칸 1: 폰  2: 비숍  3: 나이트  4: 룩  5: 퀸  6: 킹  7: 앙파상  8: out of line

class Board:
    FENMatch = {
        'P': 1,
        'p': -1,
        'B': 2,
        'b': -2,
        'N': 3,
        'n': -3,
        'R': 4,
        'r': -4,
        'Q': 5,
        'q': -5,
        'K': 6,
        'k': -6
    }

    def __init__(self, FEN='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'):
        state = Board.readFEN(FEN)
        self.board = state['board']
        self.turn = state['turn']
        self.castling = state['castling']
        self.timer50 = state['timer50']
        self.moves = state['moves']

    def show(self):
        for i in range(12):
            for j in range(10):
                print(f'{self.board[i * 10 + j]:3}', end='')
            print()


    @staticmethod
    def toIndex(file, rank):
        return 20 + (8 - rank) * 10 + file

    @staticmethod
    def readFEN(FEN):
        board_text, turn, castling, angpha, timer50, moves = FEN.split()
        
        # 보드 작성
        board = [8] * 20
        for line in board_text.split('/'):
            board.append(8)
            for l in line:
                if l in 'PBNRQKpbnrqk':
                    board.append(Board.FENMatch[l])
                else:
                    board += [0] * int(l)
            board.append(8)
        board += [8] * 20

        # 앙파상
        if angpha != '-':
            f, r = angpha
            file = ord(f) - 96
            rank = int(r)
            board[Board.toIndex(file, rank)] = 7

        # 캐슬링
        canCastle = {'wk': False, 'wq': False, 'bk': False, 'bq': False}
        if 'K' in castling:
            canCastle['wk'] = True
        if 'Q' in castling:
            canCastle['wq'] = True
        if 'k' in castling:
            canCastle['bk'] = True
        if 'q' in castling:
            canCastle['bq'] = True
        nowTurn = True if turn == 'w' else False
        return {'board': board, 'turn': nowTurn, 'castling': canCastle, 'timer50': timer50, 'moves': moves}