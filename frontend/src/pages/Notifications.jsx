import { useState, useEffect } from 'react';
import api from '../services/api';

export default function Notifications() {
  const [notifs, setNotifs] = useState([]);

  useEffect(() => {
    api.get('/api/notifications').then(res => setNotifs(res.data));
  }, []);

  const markRead = async (id) => {
    await api.put(`/api/notifications/${id}/read`);
    setNotifs(notifs.map(n => n.id === id ? { ...n, is_read: true } : n));
  };

  return (
    <div>
      <h2>Notifications</h2>
      {notifs.length === 0 && <p>No notifications yet.</p>}
      <div className="notif-list">
        {notifs.map(n => (
          <div key={n.id} className={`notif-card ${n.is_read ? '' : 'unread'}`}>
            <p>{n.message}</p>
            <p className="date">{new Date(n.created_at).toLocaleDateString()}</p>
            {!n.is_read && <button className="btn btn-small" onClick={() => markRead(n.id)}>Mark Read</button>}
          </div>
        ))}
      </div>
    </div>
  );
}
