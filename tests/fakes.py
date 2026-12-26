"""Scripted LangChain chat model, with no network calls."""
from collections.abc import Sequence
from typing import Any
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration,ChatResult

class FakeChatModel(BaseChatModel):
    script: list[Any]
    calls: list[list[Any]]=[]
    bound_tools: list[Any]=[]

    def __init__(self,script: list[Any]):
        super().__init__(script=script,calls=[],bound_tools=[])

    @property
    def _llm_type(self) -> str: return 'quickbasket-scripted'

    def bind_tools(self,tools: Sequence[Any],**kwargs: Any):
        self.bound_tools=list(tools)
        return self

    def _generate(self,messages: list[Any],stop: list[str]|None=None,run_manager: Any=None,**kwargs: Any) -> ChatResult:
        self.calls.append(list(messages))
        if not self.script: raise RuntimeError('No fake reply scripted')
        response=self.script.pop(0)
        if isinstance(response,AIMessage): message=response
        elif isinstance(response,dict):
            message=AIMessage(content='',tool_calls=[{'name':response['name'],'args':response.get('args',{}),'id':f'fake-{len(self.calls)}'}])
        else: message=AIMessage(content=str(response))
        return ChatResult(generations=[ChatGeneration(message=message)])

    def with_structured_output(self,schema: Any,**kwargs: Any):
        from langchain_core.runnables import RunnableLambda
        def respond(value):
            self.calls.append([value])
            obj=self.script.pop(0)
            return obj if isinstance(obj,schema) else schema.model_validate(obj)
        return RunnableLambda(respond)

# Phase 2 uses the same scripted model; expose the requested alias.
ScriptedChatModel = FakeChatModel

def fake_embeddings():
    from langchain_core.embeddings import DeterministicFakeEmbedding
    return DeterministicFakeEmbedding(size=64)

def memory_qdrant():
    from qdrant_client import QdrantClient
    return QdrantClient(':memory:')
