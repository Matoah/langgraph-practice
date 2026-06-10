class InnerCommand:
    """内部命令"""

    def __init__(self, command: str, intent: str):
        self._command = command
        self._intent = intent

    def get_command(self) -> str:
        return self._command

    def get_intent(self) -> str:
        return self._intent


COMMANDS = [
    InnerCommand("/全部生成", "generate_all"),
    InnerCommand("/继续生成", "resume"),
    InnerCommand("/清空", "clear"),
    InnerCommand("/帮助", "help"),
    InnerCommand("/开始审查", "review"),
    InnerCommand("/审查", "review"),
]

SPECIFY_COMMAND_PREFIX = "@"
