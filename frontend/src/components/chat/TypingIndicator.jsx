import { Bot } from "lucide-react";

function TypingIndicator() {
  return (
    <div className="flex items-start gap-3 mb-4">

      {/* AI Avatar */}
      <div className="w-10 h-10 rounded-full bg-gray-900 text-white flex items-center justify-center">
        <Bot size={20} />
      </div>

      {/* Typing Bubble */}
      <div className="bg-white border rounded-2xl px-5 py-4 shadow-md">

        <p className="text-sm text-gray-500 mb-2">
          AI is typing...
        </p>

        <div className="flex items-center gap-2">

          <span className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"></span>

          <span
            className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"
            style={{ animationDelay: "0.2s" }}
          ></span>

          <span
            className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"
            style={{ animationDelay: "0.4s" }}
          ></span>

        </div>

      </div>

    </div>
  );
}

export default TypingIndicator;