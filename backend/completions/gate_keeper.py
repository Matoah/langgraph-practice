from completions.base import LLMCompletion
from prompts.prompt_factory import get_prompt, PromptType

class GateKeeperLLMCompletion(LLMCompletion):
    """门卫LLM"""

    def _build_system_prompt(self):
        """构建系统提示"""
        return get_prompt(PromptType.GATE_KEEPER)

    @staticmethod
    def get_friendy_result():
        """获取友好的结果"""
        return """您好！我是公路工程施工组织设计智能助手，专注于帮助您解决公路工程施工组织设计相关的问题。

我的能力范围包括：
- 公路工程施工方案与工艺咨询
- 施工进度计划与资源配置
- 质量安全管理体系
- 施工平面布置与临时设施设计
- 工程量计算与成本控制
- 施工规范标准解读

如果您有公路工程施工组织设计相关的问题，请重新描述，我将竭诚为您服务！"""
