import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "../pages/Login";
import Register from "../pages/Register";
import ProtectedRoute from "./ProtectedRoute";
import Dashboard from "../pages/Dashboard";
import Chat from "../pages/Chat";
import UploadPage from "../pages/UploadPage";

function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>

        {/* Public Routes */}
        <Route path="/" element={<Login />} />
        <Route path="/register" element={<Register />} />

        {/* Protected Routes */}
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          }
        />

        <Route
    path="/chat"
    element={
        <ProtectedRoute>
            <Chat />
        </ProtectedRoute>
    }
/>

<Route
    path="/documents"
    element={<UploadPage />}
/>

      </Routes>
    </BrowserRouter>
  );
}

export default AppRoutes;