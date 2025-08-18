import React, { memo } from 'react';
import { NodeProps } from 'react-flow-renderer';
import BaseNode from '../components/BaseNode';
import { NodeData } from '../types/node';

interface LLMNodeData extends NodeData {
  model: string;
  temperature: number;
  maxTokens: number;
}

const LLMNode = memo<NodeProps>((props) => {
  const data = props.data as LLMNodeData;

  return (
    <BaseNode 
      {...props} 
      data={data}
      className="border-purple-200 bg-purple-50"
    >
      <div className="space-y-3">
        <div>
          <label className="block text-xs font-medium text-gray-700 mb-1">
            Model
          </label>
          <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent">
            <option value="gpt-4">GPT-4</option>
            <option value="gpt-3.5-turbo">GPT-3.5 Turbo</option>
            <option value="claude-3">Claude 3</option>
          </select>
        </div>
        <div>
          <label className="block text-xs font-medium text-gray-700 mb-1">
            Temperature: {data.temperature}
          </label>
          <input
            type="range"
            min="0"
            max="2"
            step="0.1"
            defaultValue={data.temperature}
            className="w-full"
          />
        </div>
        <div>
          <label className="block text-xs font-medium text-gray-700 mb-1">
            Max Tokens
          </label>
          <input
            type="number"
            defaultValue={data.maxTokens}
            className="w-full px-3 py-1 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent"
          />
        </div>
      </div>
    </BaseNode>
  );
});

LLMNode.displayName = 'LLMNode';

export default LLMNode;