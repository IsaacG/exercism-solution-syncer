import collections.abc
import enum

State = enum.IntEnum("state", [("STOPPED", enum.auto()), ("RUNNING", enum.auto()), ("READY", enum.auto())])

class Stopwatch:
    def __init__(self, clock: collections.abc.Callable[[], float]):
        self._state = State.STOPPED
        # Wrap the clock call in an int() call
        self.clock = lambda: int(clock())
        self.reset()

    def start(self) -> None:
        """Start the stopwatch. Include any prior elapsed time."""
        if self._state == State.RUNNING:
            raise RuntimeError("cannot start an already running stopwatch")
        self.lap_start = self.clock() - self.elapsed
        self._state = State.RUNNING

    def stop(self) -> None:
        """Stop the stopwatch. Record the elapsed time."""
        if self._state != State.RUNNING:
            raise RuntimeError("cannot stop a stopwatch that is not running")
        self.elapsed = self.clock() - self.lap_start
        self._state = State.STOPPED

    def reset(self) -> None:
        """Reset the state. Mark the stopwatch as ready."""
        if self._state != State.STOPPED:
            raise RuntimeError("cannot reset a stopwatch that is not stopped")
        self.laps = []
        self._state = State.READY
        self.elapsed = 0
        self.lap_start = self.clock()

    def lap(self) -> None:
        """Lap records the current elapsed time and starts a new lap."""
        if self._state != State.RUNNING:
            raise RuntimeError("cannot lap a stopwatch that is not running")
        self.laps.append(self._current_lap())
        self.lap_start = self.clock()

    def _current_lap(self) -> int:
        """Return the current lap time. This is state dependent. When running, use clock(); when stopped, use elapsed."""
        if self._state == State.RUNNING:
            return self.clock() - self.lap_start
        return self.elapsed

    def format(self, seconds: int) -> str:
        """Return the seconds in HH:MM:SS format."""
        return f"{seconds // 60 // 60:02}:{(seconds // 60) % 60:02}:{seconds % 60:02}"

    @property
    def previous_laps(self) -> list[str]:
        """Return the formatted lap times."""
        return [self.format(i) for i in self.laps]

    @property
    def total(self) -> str:
        """Return the formatted total time (sum of all laps)."""
        return self.format(sum(self.laps) + self._current_lap())

    @property
    def current_lap(self):
        """Return the formatted current lap time."""
        return self.format(self._current_lap())

    @property
    def state(self) -> str:
        """Return the current state, as a string."""
        return self._state.name.lower()

