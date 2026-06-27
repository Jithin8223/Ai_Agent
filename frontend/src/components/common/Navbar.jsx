import { Bot } from "lucide-react";

function Navbar() {
  return (
    <header className="bg-white border-b px-6 py-4 flex justify-between items-center">

      <div className="flex items-center gap-2">

        <Bot className="text-blue-600" />

        <h1 className="text-xl font-bold">
          AI Agent Dashboard
        </h1>

      </div>

      <div className="font-medium">
        Welcome 👋
      </div>

    </header>
  );
}

export default Navbar;