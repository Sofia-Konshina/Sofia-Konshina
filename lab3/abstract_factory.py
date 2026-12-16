from abc import ABC, abstractmethod


class Banner(ABC):
    @abstractmethod
    def display(self) -> str:
        pass


class Badge(ABC):
    @abstractmethod
    def symbol(self) -> str:
        pass


class ForestBanner(Banner):
    def display(self):
        return "Green banner"


class ForestBadge(Badge):
    def symbol(self):
        return "Oak"


class CastleBanner(Banner):
    def display(self):
        return "Blue banner"


class CastleBadge(Badge):
    def symbol(self):
        return "Tower"


class FactionFactory(ABC):
    @abstractmethod
    def create_banner(self) -> Banner:
        pass

    @abstractmethod
    def create_badge(self) -> Badge:
        pass


class ForestFactory(FactionFactory):
    def create_banner(self):
        return ForestBanner()

    def create_badge(self):
        return ForestBadge()


class CastleFactory(FactionFactory):
    def create_banner(self):
        return CastleBanner()

    def create_badge(self):
        return CastleBadge()


def describe_faction(factory: FactionFactory):
    banner = factory.create_banner()
    badge = factory.create_badge()
    return f"{banner.display()} / {badge.symbol()}"


if __name__ == "__main__":
    for factory in (ForestFactory(), CastleFactory()):
        print(describe_faction(factory))
