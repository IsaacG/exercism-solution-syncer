import enum


class GameOverError(RuntimeError):
    """The game is over but you tried to keep playing."""


class GameStatus(enum.Enum):
    ONGOING = enum.auto()
    WIN = enum.auto()
    LOSE = enum.auto()


class SaveTheCow:
    def __init__(self, word: str):
        self.word = word
        self.masked = ["_"] * len(self.word)
        self.guessed = set()
        self.remaining_guesses = 9
        self.status = GameStatus.ONGOING

    def guess(self, letter: str) -> None:
        if self.status != GameStatus.ONGOING:
            raise GameOverError("Cannot guess unless the game is ongoing.")
        if letter in self.word and letter not in self.guessed:
            for idx, char in enumerate(self.word):
                if char == letter:
                    self.masked[idx] = letter
            self.guessed.add(letter)
            if "_" not in self.masked:
                self.status = GameStatus.WIN
        elif self.remaining_guesses:
            self.remaining_guesses -= 1
        else:
            self.status = GameStatus.LOSE

    def get_masked_word(self) -> str:
        return "".join(self.masked)

    def get_status(self) -> GameStatus:
        return self.status
