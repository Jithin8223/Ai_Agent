import API from "./axios";

/*
|--------------------------------------------------------------------------
| Upload Document
|--------------------------------------------------------------------------
*/

export const uploadDocument = async (file, title = "") => {
  const formData = new FormData();

  formData.append("file", file);

  if (title) {
    formData.append("title", title);
  }

  const response = await API.post(
    "/rag/upload/",
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};

/*
|--------------------------------------------------------------------------
| Get Documents
|--------------------------------------------------------------------------
*/

export const getDocuments = async () => {
  const response = await API.get("/rag/documents/");

  return response.data;
};

/*
|--------------------------------------------------------------------------
| Delete Document
|--------------------------------------------------------------------------
*/

export const deleteDocument = async (id) => {
  const response = await API.delete(
    `/rag/document/${id}/`
  );

  return response.data;
};

/*
|--------------------------------------------------------------------------
| Ask Question
|--------------------------------------------------------------------------
*/

export const askDocument = async (
  question,
  documentId = null
) => {
  const response = await API.post(
    "/rag/ask/",
    {
      question,
      document_id: documentId,
    }
  );

  return response.data;
};