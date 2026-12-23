"""How the checking scripts read a text file: a failure always names the file."""


class UnreadableFile(ValueError):
    """A file that cannot be read. text holds what is left without the bytes that are no UTF-8, or None without any text."""

    def __init__(self, path, reason, text=None):
        super().__init__(f"Cannot read {path}: {reason}")
        self.path, self.text = path, text


def read(path, encoding="utf-8-sig"):
    try:
        return path.read_text(encoding=encoding)
    except UnicodeDecodeError as error:
        raise UnreadableFile(path, f"{error}. Save the file as UTF-8, because agents and these checks read it as UTF-8.",
                             path.read_text(encoding=encoding, errors="ignore")) from None
    except OSError as error:
        raise UnreadableFile(path, error) from None
