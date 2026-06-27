import { useState, useRef, useEffect } from "react";

import MessageBubble from "./MessageBubble";
import TypingIndicator from "./TypingIndicator";
import ChatInput from "./ChatInput";
import { chat } from "../../api/llm";

function ChatWindow() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: "assistant",
      content: "Hello 👋\n\nHow can I help you today?",
      time: new Date().toLocaleTimeString(),
    },
  ]);

  const [loading, setLoading] = useState(false);

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  const sendMessage = async (text) => {
    if (!text.trim() || loading) return;

    const userMessage = {
      id: Date.now(),
      role: "user",
      content: text,
      time: new Date().toLocaleTimeString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const data = await chat(text);

      const aiMessage = {
        id: Date.now() + 1,
        role: "assistant",
        content:
          data?.response || "⚠️ No response received from AI.",
        time: new Date().toLocaleTimeString(),
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (error) {
      console.error("Chat Error:", error);

      setMessages((prev) => [
        ...prev,
        {
          id: Date.now() + 1,
          role: "assistant",
          content:
            error?.response?.data?.detail ||
            "⚠️ Unable to connect to AI.",
          time: new Date().toLocaleTimeString(),
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gray-100">

      {/* Header */}
      <div className="bg-white border-b px-8 py-5 shadow-sm">
        <h1 className="text-2xl font-bold">AI Agent</h1>
        <p className="text-sm text-gray-500">
          Powered by Ollama
        </p>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-8 py-6 space-y-4">

        {messages.map((message) => (
          <MessageBubble
            key={message.id}
            message={message}
          />
        ))}

        {loading && <TypingIndicator />}

        <div ref={bottomRef}></div>

      </div>

      {/* Chat Input */}
      <ChatInput
        onSend={sendMessage}
        loading={loading}
      />

    </div>
  );
}

export default ChatWindow;