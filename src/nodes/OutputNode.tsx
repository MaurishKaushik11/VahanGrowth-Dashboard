import React, { memo } from 'react';
import { NodeProps } from 'react-flow-renderer';
import BaseNode from '../components/BaseNode';
import { NodeData } from '../types/node';

interface OutputNodeData extends NodeData {
  outputFormat: 'text' | 'json' | 'csv';
}

const OutputNode = memo<NodeProps>((props) => {
  const data = props.data as OutputNodeData;

  return (
    <BaseNode 
      {...props} 
      data={data}
      showOutputs={false}
      className="border-red-200 bg-red-50"
    >
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Output Format
        </label>
        <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-red-500 focus:border-transparent">
          <option value="text">Text</option>
          <option value="json">JSON</option>
          <option value="csv">CSV</option>
        </select>
        <div className="mt-2 p-2 bg-gray-100 rounded text-xs text-gray-600">
          Format: {data.outputFormat}
        </div>
      </div>
    </BaseNode>
  );
});

OutputNode.displayName = 'OutputNode';

export default OutputNode;