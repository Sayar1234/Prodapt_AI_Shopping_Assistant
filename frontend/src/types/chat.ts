export interface Message {
  role: "user" | "assistant";
  content: string;
}

export interface ChatResponse {
  intent: string;
  response: string;
}