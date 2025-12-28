import { useState, useEffect } from "react";
import { sendMessage, getHistory } from "../services/api";
import MessageList from "./MessageList";
import MessageInput from "./MessageInput";

function ChatWindow() {
  const [messages, setMessages] = useState([]);
  const [conversationId, setConversationId] = useState(null);

  useEffect(() => {
    const savedConversationId = localStorage.getItem("conversation_id");

    if (savedConversationId) {
      setConversationId(savedConversationId);

      getHistory(savedConversationId).then((data) => {
        setMessages(data.messages);
      });
    }
  }, []);

  const handleSend = async (text) => {
    const data = {
      user_id: 1,
      message: text,
      conversation_id: conversationId,
    };

    const response = await sendMessage(data);

    setConversationId(response.id);
    localStorage.setItem("conversation_id", response.id);
    setMessages(response.messages);
  };

  return (
    <div>
      <MessageList messages={messages} />
      <MessageInput onSend={handleSend} />
    </div>
  );
}

export default ChatWindow;
