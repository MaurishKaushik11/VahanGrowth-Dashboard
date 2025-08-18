import React from 'react';
import PipelineEditor from './components/PipelineEditor';
import './index.css';

function App() {
  return (
    <div className="App">
      <header className="bg-white border-b border-gray-200 px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center">
              <span className="text-white font-bold text-lg">V</span>
            </div>
            <h1 className="text-xl font-semibold text-gray-800">VectorShift Pipeline Editor</h1>
          </div>
          <div className="text-sm text-gray-600">
            Technical Assessment - Frontend Development
          </div>
        </div>
      </header>
      <main className="h-[calc(100vh-73px)]">
        <PipelineEditor />
      </main>
    </div>
  );
}

export default App;