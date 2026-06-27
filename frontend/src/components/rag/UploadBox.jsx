import { useRef, useState } from "react";
import { uploadDocument } from "../../api/rag";

function UploadBox({ onUploadSuccess }) {
  const fileInputRef = useRef(null);

  const [file, setFile] = useState(null);
  const [title, setTitle] = useState("");

  const [uploading, setUploading] = useState(false);
  const [progress, setProgress] = useState(0);

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const allowedTypes = [
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "text/plain",
  ];

  const handleFileChange = (e) => {
    const selected = e.target.files[0];

    if (!selected) return;

    if (!allowedTypes.includes(selected.type)) {
      setError("Only PDF, DOCX and TXT files are allowed.");
      setFile(null);
      return;
    }

    setError("");
    setMessage("");

    setFile(selected);

    if (!title) {
      setTitle(selected.name.replace(/\.[^/.]+$/, ""));
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError("Please choose a file.");
      return;
    }

    try {
      setUploading(true);
      setProgress(20);

      const response = await uploadDocument(file, title);

      setProgress(100);

      setMessage("Document uploaded successfully.");

      setFile(null);
      setTitle("");

      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }

      if (onUploadSuccess) {
        onUploadSuccess(response);
      }
    } catch (err) {
      console.error(err);

      setError(
        err.response?.data?.message ||
          "Upload failed."
      );
    } finally {
      setUploading(false);

      setTimeout(() => {
        setProgress(0);
      }, 1000);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-md p-6">

      <h2 className="text-xl font-bold mb-5">
        Upload Document
      </h2>

      {message && (
        <div className="mb-4 rounded bg-green-100 p-3 text-green-700">
          {message}
        </div>
      )}

      {error && (
        <div className="mb-4 rounded bg-red-100 p-3 text-red-700">
          {error}
        </div>
      )}

      <div className="mb-4">
        <label className="font-medium">
          Title
        </label>

        <input
          type="text"
          value={title}
          onChange={(e) =>
            setTitle(e.target.value)
          }
          className="mt-2 w-full rounded-lg border p-3"
          placeholder="Document title"
        />
      </div>

      <div className="mb-5">

        <input
          ref={fileInputRef}
          type="file"
          accept=".pdf,.docx,.txt"
          onChange={handleFileChange}
          className="block w-full rounded-lg border p-3"
        />

      </div>

      {file && (
        <div className="mb-5 rounded-lg bg-gray-100 p-4">

          <p className="font-semibold">
            {file.name}
          </p>

          <p className="text-sm text-gray-500">
            {(file.size / 1024).toFixed(2)} KB
          </p>

        </div>
      )}

      {uploading && (
        <div className="mb-5">

          <div className="mb-2 flex justify-between text-sm">

            <span>Uploading...</span>

            <span>{progress}%</span>

          </div>

          <div className="h-3 rounded bg-gray-200">

            <div
              className="h-3 rounded bg-blue-600 transition-all"
              style={{
                width: `${progress}%`,
              }}
            />

          </div>

        </div>
      )}

      <button
        onClick={handleUpload}
        disabled={uploading}
        className="w-full rounded-lg bg-blue-600 py-3 text-white hover:bg-blue-700 disabled:bg-gray-400"
      >
        {uploading
          ? "Uploading..."
          : "Upload Document"}
      </button>

      <div className="mt-6 rounded-lg border border-dashed border-gray-300 bg-gray-50 p-4 text-center text-sm text-gray-500">
        Supported formats:
        <br />
        PDF • DOCX • TXT
      </div>

    </div>
  );
}

export default UploadBox;