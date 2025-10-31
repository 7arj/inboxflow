export interface Message {
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp?: string;
}

export interface ChatRequest {
  message: string;
  conversation_history?: Message[];
  model?: string;
  temperature?: number;
  max_tokens?: number;
}

export interface ChatResponse {
  message: string;
  role: string;
  model_used: string;
  tokens_used?: number;
  timestamp: string;
}

export interface AgentTask {
  task_type: string;
  parameters: Record<string, any>;
  context?: string;
}

export interface AgentTaskResponse {
  task_id: string;
  status: 'pending' | 'running' | 'completed' | 'failed';
  result?: Record<string, any>;
  error?: string;
  timestamp: string;
}

export interface Capability {
  name: string;
  description: string;
  endpoint: string;
  parameters?: string[];
}
