import API from "./axios";

export const chat = async (message) => {
  const response = await API.post("/llm/chat/", {
    message,
  });

  return response.data;
};