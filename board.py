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
        self.selectedFile = 0
        self.selectedRank = 0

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

    # 미완
    def getLegalMoves(self, file, rank):
        moves = self.getMoves(file, rank)
        legalMoves = []
        for f, r in moves:
            if not self.checkCheck():
                legalMoves.append((f, r))
        return legalMoves

    def getMoves(self, file, rank):
        moveType = self.board[Board.toIndex(file, rank)]
        color = True if moveType > 0 else False
        moveType = abs(moveType)
        if moveType == 1:
            return self.genPawnMoves(file, rank, color)
        elif moveType == 2:
            return self.genBishopMoves(file, rank, color)
        elif moveType == 3:
            return self.genKnightMoves(file, rank, color)
        elif moveType == 4:
            return self.genRookMoves(file, rank, color)
        elif moveType == 5:
            return self.genQueenMoves(file, rank, color)
        elif moveType == 6:
            return self.genKingMoves(file, rank, color)
    

    @staticmethod
    def canWhiteMove(n):
        return n < 1 or n == 7

    @staticmethod
    def canBlackMove(n):
        return -1 < n < 8

    def genPawnMoves(self, file, rank, color):
        loc = Board.toIndex(file, rank)
        moves = []
        if color: # 백 기물일 때
            if self.board[loc - 10] == 0:
                moves.append((file, rank + 1))
                if 80 < loc < 89 and self.board[loc - 20] == 0:
                    moves.append((file, rank + 2))
            if self.board[loc - 11] < 0 or self.board[loc - 11] == 7:
                moves.append((file - 1, rank + 1))
            if self.board[loc - 9] < 0 or self.board[loc - 9] == 7:
                moves.append((file + 1, rank + 1))
        else:
            if self.board[loc + 10] == 0:
                moves.append((file, rank - 1))
                if 30 < loc < 39 and self.board[loc + 20] == 0:
                    moves.append((file, rank - 2))
            if 0 < self.board[loc + 11] < 8:
                moves.append((file + 1, rank - 1))
            if 0 < self.board[loc + 9] < 8:
                moves.append((file - 1, rank - 1))
        return moves
        
    def genKnightMoves(self, file, rank, color):
        loc = Board.toIndex(file, rank)
        moves = []
        if color: # 백 기물일 때
            if Board.canWhiteMove(self.board[loc + 21]):
                moves.append((file + 1, rank - 2))
            if Board.canWhiteMove(self.board[loc + 19]):
                moves.append((file - 1, rank - 2))
            if Board.canWhiteMove(self.board[loc + 12]):
                moves.append((file + 2, rank - 1))
            if Board.canWhiteMove(self.board[loc + 8]):
                moves.append((file - 2, rank - 1))
            if Board.canWhiteMove(self.board[loc - 21]):
                moves.append((file - 1, rank + 2))
            if Board.canWhiteMove(self.board[loc - 19]):
                moves.append((file + 1, rank + 2))
            if Board.canWhiteMove(self.board[loc - 12]):
                moves.append((file - 2, rank + 1))
            if Board.canWhiteMove(self.board[loc - 8]):
                moves.append((file + 2, rank + 1))
        else:
            if Board.canBlackMove(self.board[loc + 21]):
                moves.append((file + 1, rank - 2))
            if Board.canBlackMove(self.board[loc + 19]):
                moves.append((file - 1, rank - 2))
            if Board.canBlackMove(self.board[loc + 12]):
                moves.append((file + 2, rank - 1))
            if Board.canBlackMove(self.board[loc + 8]):
                moves.append((file - 2, rank - 1))
            if Board.canBlackMove(self.board[loc - 21]):
                moves.append((file - 1, rank + 2))
            if Board.canBlackMove(self.board[loc - 19]):
                moves.append((file + 1, rank + 2))
            if Board.canBlackMove(self.board[loc - 12]):
                moves.append((file - 2, rank + 1))
            if Board.canBlackMove(self.board[loc - 8]):
                moves.append((file + 2, rank + 1))
        return moves

    def genBishopMoves(self, file, rank, color):
            moves = []
            self.straightCheck(file, rank, color, 1, 1, moves)
            self.straightCheck(file, rank, color, -1, -1, moves)
            self.straightCheck(file, rank, color, -1, 1, moves)
            self.straightCheck(file, rank, color, 1, -1, moves)
            return moves

    def genRookMoves(self, file, rank, color):
        moves = []
        self.straightCheck(file, rank, color, 1, 0, moves)
        self.straightCheck(file, rank, color, -1, 0, moves)
        self.straightCheck(file, rank, color, 0, 1, moves)
        self.straightCheck(file, rank, color, 0, -1, moves)
        return moves

    def genQueenMoves(self, file, rank, color):
        return self.genBishopMoves(file, rank, color) + self.genRookMoves(file, rank, color)

    def genKingMoves(self, file, rank, color):
        moves = []
        loc = Board.toIndex(file, rank)
        if color: # 백 기물일 때
            if Board.canWhiteMove(self.board[loc + 10]):
                moves.append((file, rank - 1))
            if Board.canWhiteMove(self.board[loc - 10]):
                moves.append((file, rank + 1))
            if Board.canWhiteMove(self.board[loc + 1]):
                moves.append((file + 1, rank))
            if Board.canWhiteMove(self.board[loc - 1]):
                moves.append((file - 1, rank))
            if Board.canWhiteMove(self.board[loc - 11]):
                moves.append((file - 1, rank + 1))
            if Board.canWhiteMove(self.board[loc - 9]):
                moves.append((file + 1, rank + 1))
            if Board.canWhiteMove(self.board[loc + 9]):
                moves.append((file - 1, rank - 1))
            if Board.canWhiteMove(self.board[loc + 11]):
                moves.append((file + 1, rank - 1))
        else:
            if Board.canBlackMove(self.board[loc + 10]):
                moves.append((file, rank - 1))
            if Board.canBlackMove(self.board[loc - 10]):
                moves.append((file, rank + 1))
            if Board.canBlackMove(self.board[loc + 1]):
                moves.append((file + 1, rank))
            if Board.canBlackMove(self.board[loc - 1]):
                moves.append((file - 1, rank))
            if Board.canBlackMove(self.board[loc - 11]):
                moves.append((file - 1, rank + 1))
            if Board.canBlackMove(self.board[loc - 9]):
                moves.append((file + 1, rank + 1))
            if Board.canBlackMove(self.board[loc + 9]):
                moves.append((file - 1, rank - 1))
            if Board.canBlackMove(self.board[loc + 11]):
                moves.append((file + 1, rank - 1))
        return moves

    def straightCheck(self, file, rank, color, df, dr, moves):
        next = self.board[Board.toIndex(file + df, rank + dr)]
        if color:
            if Board.canWhiteMove(next):
                moves.append((file + df, rank + dr))
                if next == 0 or next == 7:
                    self.straightCheck(file + df, rank + dr, color, df, dr, moves)
        else:
            if Board.canBlackMove(next):
                moves.append((file + df, rank + dr))
                if next == 0 or next == 7:
                    self.straightCheck(file + df, rank + dr, color, df, dr, moves)