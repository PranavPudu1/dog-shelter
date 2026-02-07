import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';

export default function ReviewApplications() {
  const [apps, setApps] = useState([]);

  useEffect(() => {
    api.get('/api/adoptions/all').then(res => setApps(res.data));
  }, []);

  const updateStatus = async (id, status) => {
    const res = await api.put(`/api/adoptions/${id}`, { status });
    setApps(apps.map(a => a.id === id ? res.data : a));
  };

  return (
    <div>
      <h2>Review Adoption Applications</h2>
      {apps.length === 0 && <p>No applications to review.</p>}
      <div className="app-list">
        {apps.map(app => (
          <div key={app.id} className="app-card">
            <h3>
              <Link to={`/dogs/${app.dog.id}`}>{app.dog.name}</Link>
              {' '}&larr; {app.user.name} ({app.user.email})
            </h3>
            <p><strong>Why:</strong> {app.message}</p>
            {app.living_situation && <p><strong>Living:</strong> {app.living_situation}</p>}
            {app.experience && <p><strong>Experience:</strong> {app.experience}</p>}
            <span className={`status status-${app.status}`}>{app.status}</span>
            {app.status === 'pending' && (
              <div className="app-actions">
                <button className="btn btn-approve" onClick={() => updateStatus(app.id, 'approved')}>Approve</button>
                <button className="btn btn-reject" onClick={() => updateStatus(app.id, 'rejected')}>Reject</button>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
