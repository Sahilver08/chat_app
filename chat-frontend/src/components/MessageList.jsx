function MessageList({ messages }) {
  return (
    <div className="message-list">
      {messages.map((msg, index) => (
        <div className="message" key={index}>
          <strong>{msg.sender}:</strong> {msg.content}
        </div>
      ))}
    </div>
  );
}

export default MessageList;

