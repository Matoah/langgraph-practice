from typing import List, Any, Optional, Literal, Dict, Union, Annotated
from pydantic import BaseModel, Field

RoleType = Literal["user", "assistant"]

MessageType = Literal["text", "fileProgress"]

FileStatus = Literal["uploaded"]

class FileInfo(BaseModel):
    id: str = Field(description="文件ID")

    filename: str = Field(description="文件名")

    size: int = Field(description="文件大小")

    status: FileStatus = Field(description="文件状态", default="uploaded")

class BaseMessage(BaseModel):
    id: str = Field(description="消息ID")
    role: RoleType = Field(description="消息角色", default="assistant")
    type: Optional[MessageType] = Field(description="消息类型", default="text")

class UserMessage(BaseMessage):
    role: Literal["user"] = Field(description="消息角色", default="user")
    type: MessageType = Field(description="消息类型", default="text")
    content: str = Field(description="消息内容")
    files: List[FileInfo] = Field(description="文件列表", default_factory=list)

class TextMessage(BaseMessage):
    role: Literal["assistant"] = Field(description="消息角色", default="assistant")
    type: MessageType = Field(description="消息类型", default="text")
    content: str = Field(description="消息内容")
    metadata: Dict[str, Any] = Field(description="消息元数据", default_factory=dict)

Message = Annotated[Union[UserMessage, TextMessage], Field(discriminator="role")]

class LeadState(BaseModel):
    """图状态定义"""
    messages: List[Message] = Field(description="消息历史", default_factory=list)

    query: str = Field(description="用户查询")

    task_id: str = Field(description="任务ID")

    is_related: bool = Field(description="是否与公路工程施工组织设计相关", default=False)

    file_ids: List[str] = Field(description="上传文件ID列表", default_factory=list)

