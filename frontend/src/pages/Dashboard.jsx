import DashboardLayout from "../layouts/DashboardLayout";

function Dashboard() {
  return (
    <DashboardLayout>

      <div>

        <h2 className="text-3xl font-bold mb-4">
          Dashboard
        </h2>

        <p className="text-gray-600">
          Welcome to your AI Agent.
        </p>

      </div>

    </DashboardLayout>
  );
}

export default Dashboard;