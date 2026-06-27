import { Link } from "react-router-dom";

function Register() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">

      <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-md">

        <h1 className="text-3xl font-bold text-center mb-6">
          Create Account
        </h1>

        <form>

          <div className="mb-4">
            <label>Username</label>

            <input
              type="text"
              className="w-full border rounded-lg p-3 mt-1"
            />
          </div>

          <div className="mb-4">
            <label>Email</label>

            <input
              type="email"
              className="w-full border rounded-lg p-3 mt-1"
            />
          </div>

          <div className="mb-6">
            <label>Password</label>

            <input
              type="password"
              className="w-full border rounded-lg p-3 mt-1"
            />
          </div>

          <button
            className="w-full bg-green-600 text-white py-3 rounded-lg"
          >
            Register
          </button>

        </form>

        <p className="text-center mt-5">

          Already have an account?

          <Link
            to="/"
            className="text-blue-600 ml-2"
          >
            Login
          </Link>

        </p>

      </div>

    </div>
  );
}

export default Register;