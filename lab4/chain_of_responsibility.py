"""Chain of Responsibility: route commands to the first matching handler."""

from __future__ import annotations


class RequestHandler:
    def __init__(
        self, action: str, response: str, next_handler: RequestHandler | None = None
    ) -> None:
        self._action = action
        self._response = response
        self._next_handler = next_handler

    def handle(self, action: str) -> str:
        if action == self._action:
            return self._response
        if self._next_handler is not None:
            return self._next_handler.handle(action)
        return "Unknown action"


if __name__ == "__main__":
    attack = RequestHandler("attack", "Attacking")
    chain = RequestHandler("move", "Moving", attack)
    for action in ("move", "attack", "build"):
        print(f"{action}: {chain.handle(action)}")
