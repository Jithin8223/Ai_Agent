import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { oneDark } from "react-syntax-highlighter/dist/esm/styles/prism";
import { CopyToClipboard } from "react-copy-to-clipboard";
import { User, Bot, Copy, Check } from "lucide-react";
import { useState } from "react";

function MessageBubble({ message }) {
  const [copied, setCopied] = useState(false);

  const isUser = message.role === "user";

  return (
    <div
      className={`flex mb-6 ${
        isUser ? "justify-end" : "justify-start"
      }`}
    >
      <div
        className={`flex gap-3 max-w-4xl ${
          isUser ? "flex-row-reverse" : ""
        }`}
      >
        {/* Avatar */}
        <div
          className={`w-10 h-10 rounded-full flex items-center justify-center ${
            isUser
              ? "bg-blue-600 text-white"
              : "bg-gray-800 text-white"
          }`}
        >
          {isUser ? <User size={20} /> : <Bot size={20} />}
        </div>

        {/* Message */}
        <div
          className={`rounded-xl px-4 py-3 shadow-md ${
            isUser
              ? "bg-blue-600 text-white"
              : "bg-white border"
          }`}
        >
          <ReactMarkdown
            remarkPlugins={[remarkGfm]}
            components={{
              code({
                inline,
                className,
                children,
                ...props
              }) {
                const match = /language-(\w+)/.exec(
                  className || ""
                );

                if (!inline && match) {
                  return (
                    <div className="relative">
                      {/* Copy Button */}
                      <CopyToClipboard
                        text={String(children).replace(/\n$/, "")}
                        onCopy={() => {
                          setCopied(true);
                          setTimeout(
                            () => setCopied(false),
                            2000
                          );
                        }}
                      >
                        <button className="absolute top-2 right-2 bg-gray-700 hover:bg-gray-600 text-white px-2 py-1 rounded text-xs flex items-center gap-1">
                          {copied ? (
                            <>
                              <Check size={14} />
                              Copied
                            </>
                          ) : (
                            <>
                              <Copy size={14} />
                              Copy
                            </>
                          )}
                        </button>
                      </CopyToClipboard>

                      <SyntaxHighlighter
                        style={oneDark}
                        language={match[1]}
                        PreTag="div"
                        {...props}
                      >
                        {String(children).replace(/\n$/, "")}
                      </SyntaxHighlighter>
                    </div>
                  );
                }

                return (
                  <code
                    className="bg-gray-200 px-1 rounded"
                    {...props}
                  >
                    {children}
                  </code>
                );
              },
            }}
          >
            {message.content}
          </ReactMarkdown>

          {/* Time */}
          <div
            className={`text-xs mt-2 ${
              isUser
                ? "text-blue-100"
                : "text-gray-500"
            }`}
          >
            {message.time}
          </div>
        </div>
      </div>
    </div>
  );
}

export default MessageBubble;