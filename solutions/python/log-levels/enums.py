import enum


class LogLevel(enum.Enum):
    """Represent different log levels by their verbose codes."""
    TRACE = "TRC"
    DEBUG = "DBG"
    INFO = "INF"
    WARNING = "WRN"
    WARN = "WRN"
    ERROR = "ERR"
    FATAL = "FTL"
    UNKNOWN = "UKN"


class LogLevelInt(enum.IntEnum):
    """Represent different log levels by their verbose codes."""
    TRACE = 2
    DEBUG = 3
    INFO = 4
    WARNING = 5
    WARN = 5
    ERROR = 6
    FATAL = 7
    UNKNOWN = 1


def parse_log_level(message):
    """Returns level enum for log message.

    :param message: log message (string)
    :return: enum - 'LogLevel.<level>'.  Return 'LogLevel.Unknown' if an unknown severity is passed.
    """
    level = message.split("]")[0].removeprefix("[")
    levels = {b: LogLevel(b) for a, b in get_members()}
    return levels.get(level, LogLevel.UNKNOWN)


def convert_to_short_log(log_level, message):
    """Convert a log message to its shorter format.

    :param log_level: enum - 'LogLevel.<level>'  e.g.  'LogLevel.Error'
    :param message: str - log message
    :return: enum -  'LogLevelInt.<value>` e.g. 'LogLevelInt.5'
    """
    return f"{LogLevelInt[log_level.name].value}:{message}"


def get_warn_alias():
    """Return the enum for LogLevel.Warning.

    :return: enum - 'LogLevel'.<alias>'
    """
    return LogLevel.WARN



def get_members():
    """Return all members of the enum.

    :return: list of tuples -  [(name1, value1), (name2, value2)]
    """
    return [(i.name, i.value) for i in LogLevel]
