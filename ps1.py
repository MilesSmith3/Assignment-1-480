# ps1.py
# Solve 8-puzzle problems using A*
# Created for CSI 480 @ Champlain College
# Starter Code by David Kopec
# Completed by: Miles Smith
from __future__ import annotations
from generic_search import astar, node_to_path  # you need both of these
from copy import deepcopy  # for copying boards to avoid mutation


class EightPuzzleState:
    """
    The state of the 8-puzzle.
    """
    GOAL_BOARD = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    
    def __init__(self, board: list[list[int]]):
        self.board = board
        # YOUR CODE HERE - if you would like additional initialization code

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(tuple(map(tuple, self.board)))
    
    def __str__(self) -> str:
        """
        Return string representation of this EightPuzzleState nicely.
        """
        return "\n".join([" ".join([str(x) for x in row]) for row in self.board])
    
    def __repr__(self) -> str:
        """
        Return a string representation of this EightPuzzleState as a single line string with no spaces
        """
        return "".join([str(x) for row in self.board for x in row])

# YOUR CODE HERE — add additional methods or functions
    def goal_test(self) -> bool:
        return self.board == EightPuzzleState.GOAL_BOARD

    def heuristic(self) -> int:
        """Sum of Manhattan distances of each block (not the blank) to its goal spot."""
        total = 0
        for r in range(3):
            for c in range(3):
                value = self.board[r][c]
                if value != 0:
                    goal_r, goal_c = divmod(value - 1, 3)
                    total += abs(r - goal_r) + abs(c - goal_c)
        return total

    def successors(self) -> list[EightPuzzleState]:
        """All states reachable by sliding one block into the blank space."""
        blank_r, blank_c = next((r, c) for r in range(3) for c in range(3)
                                if self.board[r][c] == 0)
        result = []
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            r, c = blank_r + dr, blank_c + dc
            if 0 <= r < 3 and 0 <= c < 3:
                new_board = deepcopy(self.board)
                new_board[blank_r][blank_c] = new_board[r][c]
                new_board[r][c] = 0
                result.append(EightPuzzleState(new_board))
        return result 
        #I used Ai to help me wrte this section of the code

def solution(puzzle_description: str) -> list[EightPuzzleState]:
    """
    Find the list of EightPuzzleStates that leads to a solution.
    puzzle_description: a string describing the puzzle to solve in the form 123450786 where 0 is the blank space, and it is assumed that each row is 3 characters long.
    """
    digits = [int(ch) for ch in puzzle_description]
    board = [digits[0:3], digits[3:6], digits[6:9]]
    initial = EightPuzzleState(board)
    result = astar(initial, EightPuzzleState.goal_test,
                   EightPuzzleState.successors, EightPuzzleState.heuristic)
    if result is None:
        return []
    return node_to_path(result)


if __name__ == "__main__":
    # This is just an example puzzle with 1 move away;
    # There are more examples in the unit tests and of course
    # you can construct your own.
    # Feel free to change this __main__ area
    # You will be graded on the unit tests, not this
    sol = solution("123450786")
    for i, state in enumerate(sol):
        print(f"State {i}")
        print(state)
    print(f"{len(sol)} states in solution")
