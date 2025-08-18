import React, { memo, useState, useEffect } from 'react';
import { Handle, Position, NodeProps } from 'react-flow-renderer';
import { NodeData } from '../types/node';

interface BaseNodeProps extends NodeProps {
  data: NodeData;
  children?: React.ReactNode;
  className?: string;
  showInputs?: boolean;
  showOutputs?: boolean;
  customHandles?: Array<{ id: string; type: 'source' | 'target'; position: Position; label?: string }>;
  minWidth?: number;
  minHeight?: number;
}

const BaseNode = memo<BaseNodeProps>(({ 
  data, 
  children, 
  className = '', 
  showInputs = true, 
  showOutputs = true,
  customHandles = [],
  minWidth = 200,
  minHeight = 80,
  selected 
}) => {
  const [dimensions, setDimensions] = useState({ width: minWidth, height: minHeight });

  const nodeClasses = `
    bg-white rounded-lg border-2 shadow-lg transition-all duration-200 p-4
    ${selected ? 'border-blue-500 shadow-blue-200' : 'border-gray-200 hover:border-gray-300'}
    ${className}
  `;

  return (
    <div 
      className={nodeClasses}
      style={{ 
        minWidth: `${dimensions.width}px`, 
        minHeight: `${dimensions.height}px` 
      }}
    >
      {/* Default input handle */}
      {showInputs && (
        <Handle
          type="target"
          position={Position.Left}
          className="w-3 h-3 bg-blue-500 border-2 border-white"
          style={{ left: '-6px' }}
        />
      )}
      
      {/* Custom handles */}
      {customHandles.map((handle, index) => (
        <Handle
          key={handle.id}
          id={handle.id}
          type={handle.type}
          position={handle.position}
          className={`w-3 h-3 ${handle.type === 'target' ? 'bg-green-500' : 'bg-orange-500'} border-2 border-white`}
          style={{ 
            [handle.position === Position.Left ? 'left' : 'right']: '-6px',
            top: `${30 + index * 25}px`
          }}
        />
      ))}

      {/* Node header */}
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center space-x-2">
          <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
          <h3 className="font-semibold text-gray-800 text-sm">{data.label}</h3>
        </div>
      </div>

      {/* Node description */}
      {data.description && (
        <p className="text-xs text-gray-600 mb-3">{data.description}</p>
      )}

      {/* Node content */}
      <div className="node-content">
        {children}
      </div>

      {/* Default output handle */}
      {showOutputs && (
        <Handle
          type="source"
          position={Position.Right}
          className="w-3 h-3 bg-orange-500 border-2 border-white"
          style={{ right: '-6px' }}
        />
      )}
    </div>
  );
});

BaseNode.displayName = 'BaseNode';

export default BaseNode;