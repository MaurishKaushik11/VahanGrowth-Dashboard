import React, { memo } from 'react';
import { NodeProps } from 'react-flow-renderer';
import BaseNode from '../components/BaseNode';
import { NodeData } from '../types/node';

interface InputNodeData extends NodeData {
  inputType: 'text' | 'number' | 'file';
  placeholder?: string;
}

const InputNode = memo<NodeProps>((props) => {
  const data = props.data as InputNodeData;

  return (
    <BaseNode 
      {...props} 
      data={data}
      showInputs={false}
      className="border-green-200 bg-green-50"
    >
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Input Type: {data.inputType}
        </label>
        <input
          type={data.inputType === 'number' ? 'number' : 'text'}
          placeholder={data.placeholder || 'Enter value...'}
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500 focus:border-transparent"
        />
      </div>
    </BaseNode>
  );
});

InputNode.displayName = 'InputNode';

export default InputNode;