import React from 'react';
import { FiPlay, FiSquare, FiMessageCircle, FiType, FiFilter, FiRefreshCw, FiGitBranch, FiLayers, FiGlobe } from 'react-icons/fi';

const nodeTypes = [
  { type: 'input', label: 'Input', icon: FiPlay, color: 'text-green-600' },
  { type: 'output', label: 'Output', icon: FiSquare, color: 'text-red-600' },
  { type: 'llm', label: 'LLM', icon: FiMessageCircle, color: 'text-purple-600' },
  { type: 'text', label: 'Text', icon: FiType, color: 'text-yellow-600' },
  { type: 'filter', label: 'Filter', icon: FiFilter, color: 'text-indigo-600' },
  { type: 'transform', label: 'Transform', icon: FiRefreshCw, color: 'text-teal-600' },
  { type: 'conditional', label: 'Conditional', icon: FiGitBranch, color: 'text-orange-600' },
  { type: 'aggregator', label: 'Aggregator', icon: FiLayers, color: 'text-pink-600' },
  { type: 'api', label: 'API', icon: FiGlobe, color: 'text-cyan-600' },
];

interface NodePaletteProps {
  onNodeAdd: (nodeType: string) => void;
}

const NodePalette: React.FC<NodePaletteProps> = ({ onNodeAdd }) => {
  return (
    <div className="w-64 bg-white border-r border-gray-200 p-4">
      <h2 className="text-lg font-semibold text-gray-800 mb-4">Node Palette</h2>
      <div className="space-y-2">
        {nodeTypes.map((nodeType) => {
          const Icon = nodeType.icon;
          return (
            <button
              key={nodeType.type}
              onClick={() => onNodeAdd(nodeType.type)}
              className="w-full flex items-center space-x-3 p-3 rounded-lg bg-gray-50 hover:bg-gray-100 transition-colors duration-200 border border-transparent hover:border-gray-200"
            >
              <Icon className={`w-5 h-5 ${nodeType.color}`} />
              <span className="text-sm font-medium text-gray-700">{nodeType.label}</span>
            </button>
          );
        })}
      </div>
    </div>
  );
};

export default NodePalette;