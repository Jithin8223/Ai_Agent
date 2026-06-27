import { useEffect, useState } from "react";
import UploadBox from "../components/rag/UploadBox";
import {
  getDocuments,
  deleteDocument,
} from "../api/rag";

function UploadPage() {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);

  const loadDocuments = async () => {
    try {
      setLoading(true);

      const data = await getDocuments();

      if (Array.isArray(data)) {
        setDocuments(data);
      } else if (Array.isArray(data.documents)) {
        setDocuments(data.documents);
      } else {
        setDocuments([]);
      }
    } catch (error) {
      console.error("Load Documents Error:", error);
      setDocuments([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDocuments();
  }, []);

  const handleDelete = async (id) => {
    if (!window.confirm("Delete this document?")) return;

    try {
      await deleteDocument(id);

      setDocuments((prev) =>
        prev.filter((doc) => doc.id !== id)
      );
    } catch (error) {
      console.error(error);
      alert("Unable to delete document.");
    }
  };

  return (
    <div className="min-h-screen bg-gray-100">

      <div className="max-w-7xl mx-auto p-8">

        <h1 className="text-4xl font-bold mb-2">
          Document RAG
        </h1>

        <p className="text-gray-600 mb-8">
          Upload PDF, DOCX or TXT documents and ask questions using AI.
        </p>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">

          <div>
            <UploadBox onUploadSuccess={loadDocuments} />
          </div>

          <div className="lg:col-span-2">

            <div className="bg-white rounded-xl shadow p-6">

              <h2 className="text-2xl font-bold mb-6">
                Uploaded Documents
              </h2>

              {loading ? (
                <div className="text-center py-10">
                  Loading...
                </div>
              ) : documents.length === 0 ? (
                <div className="text-center py-10 text-gray-500">
                  No documents uploaded.
                </div>
              ) : (
                <div className="space-y-4">

                  {documents.map((doc) => (

                    <div
                      key={doc.id}
                      className="flex justify-between items-center border rounded-lg p-5"
                    >

                      <div>

                        <h3 className="text-lg font-semibold">
                          {doc.title}
                        </h3>

                        <p className="text-gray-500 text-sm">
                          Type: {doc.file_type || "-"}
                        </p>

                        <p className="text-gray-500 text-sm">
                          Size:{" "}
                          {doc.file_size
                            ? `${(doc.file_size / 1024).toFixed(2)} KB`
                            : "-"}
                        </p>

                        <p className="text-sm mt-2">
                          Status:
                          {" "}
                          {doc.is_processed ? (
                            <span className="text-green-600 font-semibold">
                              Processed
                            </span>
                          ) : (
                            <span className="text-yellow-600 font-semibold">
                              Processing
                            </span>
                          )}
                        </p>

                        <p className="text-xs text-gray-400 mt-2">
                          Chunks: {doc.total_chunks ?? 0}
                        </p>

                      </div>

                      <button
                        onClick={() => handleDelete(doc.id)}
                        className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded"
                      >
                        Delete
                      </button>

                    </div>

                  ))}

                </div>
              )}

            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default UploadPage;