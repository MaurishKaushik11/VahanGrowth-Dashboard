import React, { memo, useState, useEffect, useRef } from 'react';
import { NodeProps, Position } from 'react-flow-renderer';
import BaseNode from '../components/BaseNode';
import { NodeData } from '../types/node';

interface TextNodeData extends NodeData {
  text: string;
}

const TextNode = memo<NodeProps>((props) => {
  const data = props.data as TextNodeData;
  const [text, setText] = useState(data.text || '');
  const [variables, setVariables] = useState<string[]>([]);
  const [dimensions, setDimensions] = useState({ width: 250, height: 120 });
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  // Extract variables from text ({{variableName}})
  useEffect(() => {
    const variableRegex = /\{\{(\s*\w+\s*)\}\}/g;
    const matches = [...text.matchAll(variableRegex)];
    const extractedVariables = matches.map(match => match[1].trim());
    const uniqueVariables = [...new Set(extractedVariables)];
    setVariables(uniqueVariables);
  }, [text]);

  // Auto-resize textarea and node
  useEffect(() => {
    if (textareaRef.current) {
      const textarea = textareaRef.current;
      textarea.style.height = 'auto';
      const scrollHeight = textarea.scrollHeight;
      const newHeight = Math.max(120, scrollHeight + 60);
      const newWidth = Math.max(250, Math.min(400, text.length * 8 + 100));
      
      setDimensions({ width: newWidth, height: newHeight });
    }
  }, [text]);

  // Create custom handles for variables
  const customHandles = variables.map((variable, index) => ({
    id: `var-${variable}`,
    type: 'target' as const,
    position: Position.Left,
    label: variable
  }));

  return (
    <BaseNode 
      {...props} 
      data={data}
      className="border-yellow-200 bg-yellow-50"
      customHandles={customHandles}
      minWidth={dimensions.width}
      minHeight={dimensions.height}
    >
      <div className="space-y-2">
        <label className="block text-xs font-medium text-gray-700">
          Text Content
        </label>
        <textarea
          ref={textareaRef}
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Enter text... Use {{variable}} for dynamic content"
          className="w-full px-3 py-2 text-sm border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-yellow-500 focus:border-transparent resize-none"
          style={{ minHeight: '60px' }}
        />
        
        {variables.length > 0 && (
          <div className="mt-2">
            <label className="block text-xs font-medium text-gray-700 mb-1">
              Variables:
            </label>
            <div className="flex flex-wrap gap-1">
              {variables.map((variable, index) => (
                <span
                  key={index}
                  className="px-2 py-1 text-xs bg-yellow-200 text-yellow-800 rounded-full"
                >
                  {variable}
                </span>
              ))}
            </div>
          </div>
        )}
      </div>
    </BaseNode>
  );
});

TextNode.displayName = 'TextNode';

export default TextNode;