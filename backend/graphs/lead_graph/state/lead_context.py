from langgraph.graph.state import CompiledStateGraph
from pydantic import BaseModel, ConfigDict


class LeadContext(BaseModel):

    model_config = ConfigDict(arbitrary_types_allowed=True)

    lead_graph: CompiledStateGraph
