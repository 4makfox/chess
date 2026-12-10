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
        self.moveCount = state['moves']
        self.angpha = state['angphaLoc']
        self.selectedFile = 0
        self.selectedRank = 0
        self.wTaken = []
        self.bTaken = []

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
        loc = -1
        if angpha != '-':
            f, r = angpha
            file = ord(f) - 96
            rank = int(r)
            loc = Board.toIndex(file, rank)
            board[loc] = 7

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
        return {'board': board, 'turn': nowTurn, 'castling': canCastle, 'timer50': int(timer50), 'moves': int(moves), 'angphaLoc': loc}

    def makeMove(self, file, rank):
        bef = Board.toIndex(self.selectedFile, self.selectedRank)
        aft = Board.toIndex(file, rank)
        pc = self.board[bef]
        atk = self.board[aft]

        # 캐슬링
        if pc == 6:
            self.castling['wk'] = False
            self.castling['wq'] = False
            if aft - bef == 2:
                self.board[98] = 0
                self.board[96] = 4
            elif aft - bef == -2:
                self.board[91] = 0
                self.board[94] = 4
        if pc == -6:
            self.castling['bk'] = False
            self.castling['bq'] = False
            if aft - bef == 2:
                self.board[28] = 0
                self.board[26] = -4
            elif aft - bef == -2:
                self.board[21] = 0
                self.board[24] = -4
        if pc == 4 and self.castling['wk'] and bef == 98:
            self.castling['wk'] = False
        if pc == 4 and self.castling['wq'] and bef == 91:
            self.castling['wq'] = False
        if pc == -4 and self.castling['bk'] and bef == 28:
            self.castling['bk'] = False
        if pc == -4 and self.castling['bq'] and bef == 21:
            self.castling['bq'] = False

        # 앙파상 초기화
        if self.angpha > 0:
            self.board[self.angpha] = 0
            self.angpha = -1

        if pc == 1 and 80 < bef < 89 and aft == bef - 20:
            self.angpha = bef - 10
            self.board[bef - 10] = 7
        elif pc == -1 and 30 < bef < 39 and aft == bef + 20:
            self.angpha = bef + 10
            self.board[bef + 10] = 7

        # taken
        if atk != 0:
            if atk == 7 and pc == 1: # 앙파상: 백->흑
                self.board[aft + 10] = 0
                self.bTaken.append(1)
            elif atk == 7 and pc == -1: # 앙파상: 흑->백
                self.board[aft - 10] = 0
                self.wTaken.append(1)
            elif atk < 0:
                self.bTaken.append(abs(atk))
            elif 0 < atk < 8:
                self.wTaken.append(atk)
            else:
                print(f'error | aft: ({file}, {rank}) atk: {atk}')
                return
        
        self.board[bef] = 0
        self.board[aft] = pc
        self.turn = not self.turn
        if self.turn:
            self.moveCount += 1
        self.selectedFile = 0
        self.selectedRank = 0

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
            # 캐슬링
            if self.castling['wk'] and self.board[96] == 0 and self.board[97] == 0: # 추후에 isAttacked(file, rank) 구현하여 이 두 칸에 대한 공격 여부도 감지
                moves.append((file + 2, rank))
            if self.castling['wq'] and self.board[94] == 0 and self.board[93] == 0 and self.board[92] == 0: # 93, 94에 대한 공격 여부 감지
                moves.append((file - 2, rank))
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
            # 캐슬링
            if self.castling['bk'] and self.board[26] == 0 and self.board[27] == 0: # 추후에 isAttacked(file, rank) 구현하여 두 칸에 대한 공격 여부도 감지
                moves.append((file + 2, rank))
            if self.castling['bq'] and self.board[24] == 0 and self.board[23] == 0 and self.board[22] == 0:
                moves.append((file - 2, rank))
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