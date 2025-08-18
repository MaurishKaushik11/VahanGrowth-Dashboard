export interface NodeData {
  label: string;
  description?: string;
  inputs?: string[];
  outputs?: string[];
  fields?: Record<string, any>;
  type: string;
}

export interface CustomNodeProps {
  id: string;
  data: NodeData;
  selected?: boolean;
}

export interface VariableHandle {
  id: string;
  name: string;
  position: { x: number; y: number };
}