from enums.inner_command import COMMANDS, SPECIFY_COMMAND_PREFIX

def is_system_command(task_id: str, query: str) -> bool:
    """判断是否是系统命令"""
    if query:
        for cmd in COMMANDS:
            if query.startswith(cmd.get_command()):
                return True
        if query.startswith(SPECIFY_COMMAND_PREFIX):
            return True
    return False