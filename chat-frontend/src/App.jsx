
import ChatWindow from "./components/ChatWindow";
import "./App.css";

function App() {
  return (
    <div className="app-container">
      <div className="chat-box">
        <h2 className="chat-title">Chat Application</h2>
        <ChatWindow />
      </div>
    </div>
  );
}

export default App;

