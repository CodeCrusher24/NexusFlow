from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="NexusFlow AI Service",
    description="Graph-based workflow orchestration AI overview engine",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Models
class NodeState(BaseModel):
    id: str
    title: str
    progress: float
    status: str
    owner: str


class GraphState(BaseModel):
    initiative_id: str
    initiative_title: str
    nodes: List[NodeState]
    blocked_nodes: List[str]


class OverviewRequest(BaseModel):
    graph_state: GraphState
    detail_level: Optional[str] = "medium"


class OverviewResponse(BaseModel):
    overview: str
    summary: str
    bottlenecks: List[str]
    recommendations: List[str]


@app.get("/")
async def root():
    return {
        "message": "NexusFlow AI Service",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/generate-overview", response_model=OverviewResponse)
async def generate_overview(request: OverviewRequest):
    """
    Generate AI-powered overview of workflow state
    
    This endpoint receives structured graph state and returns:
    - Natural language summary of current state
    - Key bottlenecks
    - Actionable recommendations
    """
    try:
        # TODO: Implement actual AI generation using Gemini/OpenAI
        # For now, returning placeholder
        
        overview = f"Initiative '{request.graph_state.initiative_title}' has {len(request.graph_state.nodes)} workflows. " \
                   f"Currently {len(request.graph_state.blocked_nodes)} are blocked."
        
        return OverviewResponse(
            overview=overview,
            summary=f"Overall health: {100 - (len(request.graph_state.blocked_nodes) / max(len(request.graph_state.nodes), 1) * 100):.0f}%",
            bottlenecks=[node_id for node_id in request.graph_state.blocked_nodes],
            recommendations=["Prioritize blocked workflows", "Check dependencies"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
