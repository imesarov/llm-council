import './Sidebar.css';

export default function Sidebar({
  conversations,
  currentConversationId,
  onSelectConversation,
  onNewConversation,
}) {
  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <h1>AI vijeće</h1>
        <button className="new-conversation-btn" onClick={onNewConversation}>
          + Novi razgovor
        </button>
      </div>

      <div className="conversation-list">
        {conversations.length === 0 ? (
          <div className="no-conversations">Još nema razgovora</div>
        ) : (
          conversations.map((conv) => (
            <div
              key={conv.id}
              className={`conversation-item ${
                conv.id === currentConversationId ? 'active' : ''
              }`}
              onClick={() => onSelectConversation(conv.id)}
            >
              <div className="conversation-title">
                {conv.title || 'Novi razgovor'}
              </div>
              <div className="conversation-meta">
                {conv.message_count} poruka
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
