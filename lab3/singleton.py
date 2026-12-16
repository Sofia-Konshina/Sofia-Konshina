class GameSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.difficulty = "normal"
        return cls._instance


if __name__ == "__main__":
    settings = GameSettings()
    settings.difficulty = "hard"
    assert GameSettings() is settings
    print(GameSettings().difficulty)
