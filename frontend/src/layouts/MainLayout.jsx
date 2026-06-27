import Sidebar from "../components/sidebar/Sidebar";

function MainLayout({ children }) {
  return (
    <div className="flex h-screen overflow-hidden bg-gray-100">
      <Sidebar />

      <main className="flex-1">
        {children}
      </main>
    </div>
  );
}

export default MainLayout;