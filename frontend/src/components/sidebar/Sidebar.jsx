import { Link, useLocation, useNavigate } from "react-router-dom";
import {
  LayoutDashboard,
  MessageSquare,
  FileText,
  Settings,
  LogOut,
} from "lucide-react";

function Sidebar() {
  const location = useLocation();
  const navigate = useNavigate();

  const menu = [
    {
      title: "Dashboard",
      icon: <LayoutDashboard size={20} />,
      path: "/dashboard",
    },
    {
      title: "Chat",
      icon: <MessageSquare size={20} />,
      path: "/chat",
    },
    {
      title: "Documents",
      icon: <FileText size={20} />,
      path: "/documents",
    },
    {
      title: "Settings",
      icon: <Settings size={20} />,
      path: "/settings",
    },
  ];

  const handleLogout = () => {
    localStorage.removeItem("access");
    localStorage.removeItem("refresh");

    navigate("/login");
  };

  return (
    <aside className="w-64 bg-gray-900 text-white flex flex-col h-screen">

      {/* Logo */}
      <div className="p-6 text-2xl font-bold border-b border-gray-700">
        AI Agent
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-4">

        {menu.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`flex items-center gap-3 p-3 rounded-lg mb-2 transition ${
              location.pathname === item.path
                ? "bg-blue-600"
                : "hover:bg-gray-800"
            }`}
          >
            {item.icon}
            <span>{item.title}</span>
          </Link>
        ))}

      </nav>

      {/* Logout */}
      <div className="p-4 border-t border-gray-700">

        <button
          onClick={handleLogout}
          className="flex items-center gap-3 w-full p-3 rounded-lg hover:bg-red-600 transition"
        >
          <LogOut size={20} />
          <span>Logout</span>
        </button>

      </div>

    </aside>
  );
}

export default Sidebar;