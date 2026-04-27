import { useState } from "react";
import MessageBubble from "./MessageBubble";
import InputBox from "./InputBox";
import type { Message } from "../types/chat";
import { sendMessage } from "../services/api";

export default function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content: "Hi 👋 I'm your shopping assistant. How can I help you today?"
    }
  ]);

  const [loading, setLoading] = useState(false);

  const handleSend = async (text: string) => {
    const userMessage: Message = { role: "user", content: text };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const res = await sendMessage("user_1", text);

      const botMessage: Message = {
        role: "assistant",
        content: `Intent: ${res.intent}\n\n${res.response}`
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Error connecting to server." }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen max-w-2xl mx-auto bg-gray-100">
      
      {/* Header */}
      <div className="p-4 bg-white shadow text-center font-semibold">
        🛍️ AI Shopping Assistant
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4">
        {messages.map((msg, idx) => (
          <MessageBubble key={idx} message={msg} />
        ))}

        {loading && (
          <div className="text-sm text-gray-500">Thinking...</div>
        )}
      </div>

      {/* Input */}
      <InputBox onSend={handleSend} loading={loading} />
    </div>
  );
}