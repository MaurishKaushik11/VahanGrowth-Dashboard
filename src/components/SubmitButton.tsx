import React, { useState } from 'react';
import { Node, Edge } from 'react-flow-renderer';
import { FiSend, FiLoader } from 'react-icons/fi';

interface SubmitButtonProps {
  nodes: Node[];
  edges: Edge[];
}

interface PipelineResponse {
  num_nodes: number;
  num_edges: number;
  is_dag: boolean;
}

const SubmitButton: React.FC<SubmitButtonProps> = ({ nodes, edges }) => {
  const [loading, setLoading] = useState(false);

  const validateDAG = (nodes: Node[], edges: Edge[]): boolean => {
    // Create adjacency list
    const graph: Record<string, string[]> = {};
    nodes.forEach(node => {
      graph[node.id] = [];
    });
    
    edges.forEach(edge => {
      if (graph[edge.source]) {
        graph[edge.source].push(edge.target);
      }
    });

    // DFS to detect cycles
    const visited = new Set<string>();
    const recursionStack = new Set<string>();

    const hasCycle = (nodeId: string): boolean => {
      if (recursionStack.has(nodeId)) return true;
      if (visited.has(nodeId)) return false;

      visited.add(nodeId);
      recursionStack.add(nodeId);

      for (const neighbor of graph[nodeId] || []) {
        if (hasCycle(neighbor)) return true;
      }

      recursionStack.delete(nodeId);
      return false;
    };

    for (const nodeId of Object.keys(graph)) {
      if (!visited.has(nodeId)) {
        if (hasCycle(nodeId)) return false;
      }
    }

    return true;
  };

  const handleSubmit = async () => {
    setLoading(true);

    try {
      const pipelineData = {
        nodes: nodes.map(node => ({
          id: node.id,
          type: node.type,
          data: node.data,
          position: node.position,
        })),
        edges: edges.map(edge => ({
          id: edge.id,
          source: edge.source,
          target: edge.target,
        })),
      };

      const apiBase = (import.meta as any).env?.VITE_API_URL as string | undefined;
      let responseData: PipelineResponse;

      // Prefer real backend if available (env), otherwise try Vercel Serverless Function, then fallback to simulation
      const candidateUrl = apiBase
        ? `${apiBase.replace(/\/+$/, '')}/pipelines/parse`
        : `/api/pipelines/parse`;

      try {
        const res = await fetch(candidateUrl, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(pipelineData),
        });
        if (!res.ok) throw new Error(`Backend error: ${res.status} ${res.statusText}`);
        responseData = await res.json();
      } catch (e) {
        // Fallback to local simulation
        await new Promise(resolve => setTimeout(resolve, 500));
        const isDag = validateDAG(nodes, edges);
        responseData = {
          num_nodes: nodes.length,
          num_edges: edges.length,
          is_dag: isDag,
        };
      }

      const alertMessage = `Pipeline Analysis Results:

📊 Number of Nodes: ${responseData.num_nodes}
🔗 Number of Edges: ${responseData.num_edges}
${responseData.is_dag ? '✅' : '❌'} Is Valid DAG: ${responseData.is_dag ? 'Yes' : 'No'}

${responseData.is_dag 
  ? 'Your pipeline is valid and can be executed!' 
  : 'Warning: Your pipeline contains cycles and cannot be executed as a DAG.'
}`;

      alert(alertMessage);
    } catch (error) {
      console.error('Error submitting pipeline:', error);
      alert('Error analyzing pipeline. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <button
      onClick={handleSubmit}
      disabled={loading || nodes.length === 0}
      className={`
        flex items-center space-x-2 px-6 py-3 rounded-lg font-medium transition-all duration-200
        ${loading || nodes.length === 0
          ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
          : 'bg-blue-600 hover:bg-blue-700 text-white shadow-lg hover:shadow-xl'
        }
      `}
    >
      {loading ? (
        <>
          <FiLoader className="w-4 h-4 animate-spin" />
          <span>Analyzing...</span>
        </>
      ) : (
        <>
          <FiSend className="w-4 h-4" />
          <span>Submit Pipeline</span>
        </>
      )}
    </button>
  );
};

export default SubmitButton;