import API from "./axios";

export const getConversations = () =>
    API.get("/memory/conversations/");

export const createConversation = () =>
    API.post("/memory/conversations/");

export const getMessages = (id) =>
    API.get(`/memory/messages/${id}/`);

export const deleteConversation = (id) =>
    API.delete(`/memory/conversations/${id}/`);