// Vercel Serverless Function to parse and validate pipeline
// Deployed automatically with the Next.js/Vite output on Vercel under /api/pipelines/parse

import type { VercelRequest, VercelResponse } from '@vercel/node';

interface NodeData {
  id: string;
  type: string;
  data: Record<string, unknown>;
  position: { x: number; y: number };
}

interface EdgeData {
  id: string;
  source: string;
  target: string;
}

interface PipelineData {
  nodes: NodeData[];
  edges: EdgeData[];
}

function isDAG(nodes: NodeData[], edges: EdgeData[]): boolean {
  const graph: Record<string, string[]> = {};
  nodes.forEach(n => { graph[n.id] = []; });
  edges.forEach(e => { if (graph[e.source]) graph[e.source].push(e.target); });

  const visited = new Set<string>();
  const stack = new Set<string>();

  const hasCycle = (id: string): boolean => {
    if (stack.has(id)) return true;
    if (visited.has(id)) return false;
    visited.add(id);
    stack.add(id);
    for (const nb of graph[id] || []) {
      if (hasCycle(nb)) return true;
    }
    stack.delete(id);
    return false;
  };

  for (const id of Object.keys(graph)) {
    if (!visited.has(id) && hasCycle(id)) return false;
  }
  return true;
}

export default function handler(req: VercelRequest, res: VercelResponse) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method Not Allowed' });

  try {
    const body = req.body as PipelineData;
    if (!body || !Array.isArray(body.nodes) || !Array.isArray(body.edges)) {
      return res.status(400).json({ error: 'Invalid payload' });
    }

    const result = {
      num_nodes: body.nodes.length,
      num_edges: body.edges.length,
      is_dag: isDAG(body.nodes, body.edges),
    };

    return res.status(200).json(result);
  } catch (err) {
    console.error(err);
    return res.status(500).json({ error: 'Internal Server Error' });
  }
}