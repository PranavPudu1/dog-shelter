import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';

export default function Dogs() {
  const [dogs, setDogs] = useState([]);
  const [filter, setFilter] = useState({ status: 'available', size: '', gender: '' });

  useEffect(() => {
    const params = new URLSearchParams();
    Object.entries(filter).forEach(([k, v]) => { if (v) params.set(k, v); });
    api.get(`/api/dogs?${params}`).then(res => setDogs(res.data));
  }, [filter]);

  return (
    <div>
      <h2>Available Dogs</h2>
      <div className="filters">
        <select value={filter.size} onChange={e => setFilter({ ...filter, size: e.target.value })}>
          <option value="">All Sizes</option>
          <option value="small">Small</option>
          <option value="medium">Medium</option>
          <option value="large">Large</option>
        </select>
        <select value={filter.gender} onChange={e => setFilter({ ...filter, gender: e.target.value })}>
          <option value="">All Genders</option>
          <option value="male">Male</option>
          <option value="female">Female</option>
        </select>
      </div>
      <div className="dog-grid">
        {dogs.length === 0 && <p>No dogs found matching your filters.</p>}
        {dogs.map(dog => (
          <Link to={`/dogs/${dog.id}`} key={dog.id} className="dog-card">
            <img src={dog.photo_url || 'https://placedog.net/300/200'} alt={dog.name} />
            <div className="dog-card-info">
              <h3>{dog.name}</h3>
              <p>{dog.breed}</p>
              <p>{dog.age_years}y {dog.age_months}m &middot; {dog.size} &middot; {dog.gender}</p>
              <span className={`status status-${dog.status}`}>{dog.status}</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
