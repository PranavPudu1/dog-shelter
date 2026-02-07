import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';

export default function MyApplications() {
  const [apps, setApps] = useState([]);

  useEffect(() => {
    api.get('/api/adoptions').then(res => setApps(res.data));
  }, []);

  return (
    <div>
      <h2>My Applications</h2>
      {apps.length === 0 && <p>You haven't applied to adopt any dogs yet.</p>}
      <div className="app-list">
        {apps.map(app => (
          <div key={app.id} className="app-card">
            <Link to={`/dogs/${app.dog.id}`}>
              <h3>{app.dog.name}</h3>
            </Link>
            <p>{app.message}</p>
            <span className={`status status-${app.status}`}>{app.status}</span>
            <p className="date">Applied {new Date(app.created_at).toLocaleDateString()}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
