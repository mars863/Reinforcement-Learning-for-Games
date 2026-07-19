try:
    from IPython.display import clear_output
except Exception:
    def clear_output(wait=True):
        pass


class Env:
    def reset(self):
        """
        Creates a new board.

        Numbers 1-9 represent empty cells.
        """

        self.board = [
            [1,2,3],
            [4,5,6],
            [7,8,9]
        ]

        return self.board
    def display(self):

        clear_output(wait=True)

        for row in self.board:

            print("+---+---+---+")

            print(f"| {row[0]} | {row[1]} | {row[2]} |")

        print("+---+---+---+")
    def available_actions(self):

        actions = []

        if self.board[0][0] not in ["X","O"]:
            actions.append(1)

        if self.board[0][1] not in ["X","O"]:
            actions.append(2)

        if self.board[0][2] not in ["X","O"]:
            actions.append(3)

        if self.board[1][0] not in ["X","O"]:
            actions.append(4)

        if self.board[1][1] not in ["X","O"]:
            actions.append(5)

        if self.board[1][2] not in ["X","O"]:
            actions.append(6)

        if self.board[2][0] not in ["X","O"]:
            actions.append(7)

        if self.board[2][1] not in ["X","O"]:
            actions.append(8)

        if self.board[2][2] not in ["X","O"]:
            actions.append(9)

        return actions
    def get_state(self, symbol=None):

        state = []

        state.append(self.board[0][0])
        state.append(self.board[0][1])
        state.append(self.board[0][2])

        state.append(self.board[1][0])
        state.append(self.board[1][1])
        state.append(self.board[1][2])

        state.append(self.board[2][0])
        state.append(self.board[2][1])
        state.append(self.board[2][2])

        board_state = tuple(state)

        if symbol is None:
            return board_state

        return (board_state, symbol)
    def make_move(self, action, symbol):
        """
        action -> Position (1 to 9)
        symbol -> "X" or "O"

        Returns:
            True  -> Move successful
            False -> Position already occupied
        """

        if action == 1:
            if self.board[0][0] in ["X", "O"]:
                return False
            else:
                self.board[0][0] = symbol
                return True

        elif action == 2:
            if self.board[0][1] in ["X", "O"]:
                return False
            else:
                self.board[0][1] = symbol
                return True

        elif action == 3:
            if self.board[0][2] in ["X", "O"]:
                return False
            else:
                self.board[0][2] = symbol
                return True

        elif action == 4:
            if self.board[1][0] in ["X", "O"]:
                return False
            else:
                self.board[1][0] = symbol
                return True

        elif action == 5:
            if self.board[1][1] in ["X", "O"]:
                return False
            else:
                self.board[1][1] = symbol
                return True

        elif action == 6:
            if self.board[1][2] in ["X", "O"]:
                return False
            else:
                self.board[1][2] = symbol
                return True

        elif action == 7:
            if self.board[2][0] in ["X", "O"]:
                return False
            else:
                self.board[2][0] = symbol
                return True

        elif action == 8:
            if self.board[2][1] in ["X", "O"]:
                return False
            else:
                self.board[2][1] = symbol
                return True

        elif action == 9:
            if self.board[2][2] in ["X", "O"]:
                return False
            else:
                self.board[2][2] = symbol
                return True
    def check_winner(self, symbol):
        """
        Checks whether the given symbol
        ("X" or "O") has won the game.

        Returns:
            True  -> Winner Found
            False -> No Winner
        """

        # -------------------------
        # Check Rows
        # -------------------------

        for i in range(len(self.board)):

            row = []

            for j in range(len(self.board)):
                row.append(self.board[i][j])

            if row == [symbol, symbol, symbol]:
                return True

        # -------------------------
        # Check Columns
        # -------------------------

        for i in range(len(self.board)):

            col = []

            for j in range(len(self.board)):
                col.append(self.board[j][i])

            if col == [symbol, symbol, symbol]:
                return True

        # -------------------------
        # Check Main Diagonal
        # -------------------------

        diagonal1 = []

        for i in range(len(self.board)):
            diagonal1.append(self.board[i][i])

        if diagonal1 == [symbol, symbol, symbol]:
            return True

        # -------------------------
        # Check Second Diagonal
        # -------------------------

        diagonal2 = []

        for i in range(len(self.board)):
            diagonal2.append(self.board[i][2-i])

        if diagonal2 == [symbol, symbol, symbol]:
            return True

        return False
    def is_draw(self):
        """
        Checks whether the game is a draw.

        Returns:
            True  -> Draw
            False -> Game not finished
        """

        # If anyone has already won,
        # it is NOT a draw.

        if self.check_winner("X"):
            return False

        if self.check_winner("O"):
            return False

        # Check every position on the board

        for i in range(len(self.board)):

            for j in range(len(self.board)):

                # If any number is still present,
                # game is not over.

                if self.board[i][j] not in ["X", "O"]:
                    return False

        # Board is full
        # Nobody won

        return True
    def step(self, action, symbol):
        """
        Performs one move.

        Input

        action -> Position (1-9)

        symbol -> X or O

        Returns

        next_state
        reward
        done
        """

        # -------------------------
        # Try to place the symbol
        # -------------------------

        valid = self.make_move(action, symbol)

        # Invalid move

        if valid == False:

            return self.get_state(), -1, True

        # -------------------------
        # Check Winner
        # -------------------------

        if self.check_winner(symbol):

            return self.get_state(), 1, True

        # -------------------------
        # Check Draw
        # -------------------------

        if self.is_draw():

            return self.get_state(), 0, True

        # -------------------------
        # Continue Game
        # -------------------------

        return self.get_state(), 0, False
