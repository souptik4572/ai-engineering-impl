from typing import Any, cast

from openai.types.chat import ChatCompletionMessage, ChatCompletionMessageParam


def to_message_param(message: ChatCompletionMessage | dict[str, Any]) -> ChatCompletionMessageParam:
    if isinstance(message, ChatCompletionMessage):
        message = message.model_dump(exclude_none=True)
    return cast(ChatCompletionMessageParam, message)
