import React, { memo } from 'react';
import { NodeProps } from 'react-flow-renderer';
import BaseNode from '../components/BaseNode';
import { NodeData } from '../types/node';

// 1. Filter Node
export const FilterNode = memo<NodeProps>((props) => {
  const data = props.data as NodeData;

  return (
    <BaseNode {...props} data={data} className="border-indigo-200 bg-indigo-50">
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Filter Condition
        </label>
        <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent">
          <option value="equals">Equals</option>
          <option value="contains">Contains</option>
          <option value="greater">Greater Than</option>
          <option value="less">Less Than</option>
        </select>
        <input
          type="text"
          placeholder="Filter value..."
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
        />
      </div>
    </BaseNode>
  );
});

// 2. Transform Node
export const TransformNode = memo<NodeProps>((props) => {
  const data = props.data as NodeData;

  return (
    <BaseNode {...props} data={data} className="border-teal-200 bg-teal-50">
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Transformation Type
        </label>
        <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent">
          <option value="uppercase">Uppercase</option>
          <option value="lowercase">Lowercase</option>
          <option value="trim">Trim Whitespace</option>
          <option value="reverse">Reverse</option>
        </select>
        <div className="text-xs text-gray-600">
          Applies transformation to input data
        </div>
      </div>
    </BaseNode>
  );
});

// 3. Conditional Node
export const ConditionalNode = memo<NodeProps>((props) => {
  const data = props.data as NodeData;

  return (
    <BaseNode {...props} data={data} className="border-orange-200 bg-orange-50">
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          If-Then-Else Logic
        </label>
        <input
          type="text"
          placeholder="Condition..."
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-orange-500 focus:border-transparent"
        />
        <div className="flex space-x-2">
          <input
            type="text"
            placeholder="Then value..."
            className="flex-1 px-2 py-1 text-xs border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-orange-500 focus:border-transparent"
          />
          <input
            type="text"
            placeholder="Else value..."
            className="flex-1 px-2 py-1 text-xs border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-orange-500 focus:border-transparent"
          />
        </div>
      </div>
    </BaseNode>
  );
});

// 4. Aggregator Node
export const AggregatorNode = memo<NodeProps>((props) => {
  const data = props.data as NodeData;

  return (
    <BaseNode {...props} data={data} className="border-pink-200 bg-pink-50">
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Aggregation Function
        </label>
        <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-pink-500 focus:border-transparent">
          <option value="sum">Sum</option>
          <option value="average">Average</option>
          <option value="count">Count</option>
          <option value="min">Minimum</option>
          <option value="max">Maximum</option>
        </select>
        <div className="text-xs text-gray-600">
          Combines multiple inputs into single output
        </div>
      </div>
    </BaseNode>
  );
});

// 5. API Node
export const APINode = memo<NodeProps>((props) => {
  const data = props.data as NodeData;

  return (
    <BaseNode {...props} data={data} className="border-cyan-200 bg-cyan-50">
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          API Configuration
        </label>
        <select className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent">
          <option value="GET">GET</option>
          <option value="POST">POST</option>
          <option value="PUT">PUT</option>
          <option value="DELETE">DELETE</option>
        </select>
        <input
          type="url"
          placeholder="API endpoint..."
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent"
        />
        <textarea
          placeholder="Request headers (JSON)..."
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:border-transparent"
          rows={2}
        />
      </div>
    </BaseNode>
  );
});

FilterNode.displayName = 'FilterNode';
TransformNode.displayName = 'TransformNode';
ConditionalNode.displayName = 'ConditionalNode';
AggregatorNode.displayName = 'AggregatorNode';
APINode.displayName = 'APINode';