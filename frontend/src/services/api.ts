import type { ChatResponse } from "../types/chat";

const BASE_URL = "http://localhost:8000";

export async function sendMessage(user_id: string, message: string): Promise<ChatResponse> {
  const res = await fetch(`${BASE_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      user_id,
      message
    })
  });

  if (!res.ok) {
    throw new Error("Failed to fetch response");
  }

  return res.json();
}