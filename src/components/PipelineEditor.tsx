import React, { useCallback, useState } from 'react';
import ReactFlow, {
  addEdge,
  Background,
  Controls,
  MiniMap,
  useNodesState,
  useEdgesState,
  Connection,
  Edge,
  Node,
  ReactFlowProvider,
} from 'react-flow-renderer';
import { v4 as uuidv4 } from 'uuid';

import InputNode from '../nodes/InputNode';
import OutputNode from '../nodes/OutputNode';
import LLMNode from '../nodes/LLMNode';
import TextNode from '../nodes/TextNode';
import { FilterNode, TransformNode, ConditionalNode, AggregatorNode, APINode } from '../nodes/CustomNodes';

import NodePalette from './NodePalette';
import SubmitButton from './SubmitButton';

const nodeTypes = {
  input: InputNode,
  output: OutputNode,
  llm: LLMNode,
  text: TextNode,
  filter: FilterNode,
  transform: TransformNode,
  conditional: ConditionalNode,
  aggregator: AggregatorNode,
  api: APINode,
};

const initialNodes: Node[] = [
  {
    id: '1',
    type: 'input',
    position: { x: 100, y: 100 },
    data: { 
      label: 'Input', 
      description: 'Data input source',
      inputType: 'text',
      placeholder: 'Enter your input...',
      type: 'input'
    },
  },
  {
    id: '2',
    type: 'text',
    position: { x: 400, y: 100 },
    data: { 
      label: 'Text Processing', 
      description: 'Process and transform text',
      text: 'Hello {{name}}, welcome to {{platform}}!',
      type: 'text'
    },
  },
  {
    id: '3',
    type: 'output',
    position: { x: 700, y: 100 },
    data: { 
      label: 'Output', 
      description: 'Final output destination',
      outputFormat: 'text',
      type: 'output'
    },
  },
];

const initialEdges: Edge[] = [
  { id: 'e1-2', source: '1', target: '2' },
  { id: 'e2-3', source: '2', target: '3' },
];

const PipelineEditor: React.FC = () => {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  const onConnect = useCallback(
    (params: Connection) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  );

  const onNodeAdd = useCallback((nodeType: string) => {
    const newNode: Node = {
      id: uuidv4(),
      type: nodeType,
      position: { 
        x: Math.random() * 400 + 200, 
        y: Math.random() * 400 + 200 
      },
      data: getNodeData(nodeType),
    };
    setNodes((nds) => [...nds, newNode]);
  }, [setNodes]);

  const getNodeData = (nodeType: string) => {
    const baseData = { type: nodeType };
    
    switch (nodeType) {
      case 'input':
        return { 
          ...baseData,
          label: 'Input', 
          description: 'Data input source',
          inputType: 'text',
          placeholder: 'Enter value...'
        };
      case 'output':
        return { 
          ...baseData,
          label: 'Output', 
          description: 'Data output destination',
          outputFormat: 'text'
        };
      case 'llm':
        return { 
          ...baseData,
          label: 'LLM', 
          description: 'Large Language Model processing',
          model: 'gpt-4',
          temperature: 0.7,
          maxTokens: 150
        };
      case 'text':
        return { 
          ...baseData,
          label: 'Text', 
          description: 'Text processing with variables',
          text: 'Enter your text here...'
        };
      case 'filter':
        return { 
          ...baseData,
          label: 'Filter', 
          description: 'Filter data based on conditions'
        };
      case 'transform':
        return { 
          ...baseData,
          label: 'Transform', 
          description: 'Transform data format'
        };
      case 'conditional':
        return { 
          ...baseData,
          label: 'Conditional', 
          description: 'If-then-else logic'
        };
      case 'aggregator':
        return { 
          ...baseData,
          label: 'Aggregator', 
          description: 'Combine multiple inputs'
        };
      case 'api':
        return { 
          ...baseData,
          label: 'API Call', 
          description: 'External API integration'
        };
      default:
        return { ...baseData, label: 'Unknown', description: 'Unknown node type' };
    }
  };

  return (
    <div className="h-screen flex">
      <NodePalette onNodeAdd={onNodeAdd} />
      
      <div className="flex-1 relative">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          onConnect={onConnect}
          nodeTypes={nodeTypes}
          fitView
          className="bg-gray-50"
        >
          <Background color="#e5e7eb" gap={16} />
          <Controls className="bg-white border border-gray-200 rounded-lg" />
          <MiniMap 
            className="bg-white border border-gray-200 rounded-lg"
            nodeColor="#3b82f6"
            maskColor="rgba(0, 0, 0, 0.1)"
          />
        </ReactFlow>
        
        <div className="absolute top-4 right-4">
          <SubmitButton nodes={nodes} edges={edges} />
        </div>
      </div>
    </div>
  );
};

const PipelineEditorWrapper: React.FC = () => (
  <ReactFlowProvider>
    <PipelineEditor />
  </ReactFlowProvider>
);

export default PipelineEditorWrapper;