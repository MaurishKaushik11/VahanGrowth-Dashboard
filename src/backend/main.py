# FastAPI Backend Simulation
# This file demonstrates the expected backend structure
# In a real implementation, you would run this with: uvicorn main:app --reload

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI()

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NodeData(BaseModel):
    id: str
    type: str
    data: Dict[str, Any]
    position: Dict[str, float]

class EdgeData(BaseModel):
    id: str
    source: str
    target: str

class PipelineData(BaseModel):
    nodes: List[NodeData]
    edges: List[EdgeData]

class PipelineResponse(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool

def is_dag(nodes: List[NodeData], edges: List[EdgeData]) -> bool:
    """Check if the pipeline forms a directed acyclic graph (DAG)"""
    # Build adjacency list
    graph = {node.id: [] for node in nodes}
    for edge in edges:
        if edge.source in graph:
            graph[edge.source].append(edge.target)
    
    # DFS to detect cycles
    visited = set()
    recursion_stack = set()
    
    def has_cycle(node_id: str) -> bool:
        if node_id in recursion_stack:
            return True
        if node_id in visited:
            return False
        
        visited.add(node_id)
        recursion_stack.add(node_id)
        
        for neighbor in graph.get(node_id, []):
            if has_cycle(neighbor):
                return True
        
        recursion_stack.remove(node_id)
        return False
    
    for node_id in graph.keys():
        if node_id not in visited:
            if has_cycle(node_id):
                return False
    
    return True

@app.post("/pipelines/parse", response_model=PipelineResponse)
async def parse_pipeline(pipeline: PipelineData):
    """
    Analyze pipeline structure and validate if it forms a DAG
    """
    num_nodes = len(pipeline.nodes)
    num_edges = len(pipeline.edges)
    is_valid_dag = is_dag(pipeline.nodes, pipeline.edges)
    
    return PipelineResponse(
        num_nodes=num_nodes,
        num_edges=num_edges,
        is_dag=is_valid_dag
    )

@app.get("/")
async def root():
    return {"message": "VectorShift Pipeline Backend API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)