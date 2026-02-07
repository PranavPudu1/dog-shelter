import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import api from '../services/api';
import { useAuth } from '../context/AuthContext';

export default function DogDetail() {
  const { id } = useParams();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [dog, setDog] = useState(null);
  const [showForm, setShowForm] = useState(false);
  const [form, setForm] = useState({ message: '', living_situation: '', experience: '' });
  const [submitted, setSubmitted] = useState(false);

  useEffect(() => {
    api.get(`/api/dogs/${id}`).then(res => setDog(res.data));
  }, [id]);

  const handleApply = async (e) => {
    e.preventDefault();
    await api.post('/api/adoptions', { dog_id: dog.id, ...form });
    setSubmitted(true);
    setShowForm(false);
  };

  if (!dog) return <p>Loading...</p>;

  return (
    <div className="dog-detail">
      <img src={dog.photo_url || 'https://placedog.net/500/400'} alt={dog.name} />
      <div className="dog-detail-info">
        <h2>{dog.name}</h2>
        <p className="breed">{dog.breed}</p>
        <p>{dog.age_years} years {dog.age_months} months &middot; {dog.size} &middot; {dog.gender}</p>
        <p>{dog.description}</p>
        {dog.special_needs && <p><strong>Special needs:</strong> {dog.special_needs}</p>}
        <span className={`status status-${dog.status}`}>{dog.status}</span>

        {submitted && <p className="success">Application submitted! Check your notifications for updates.</p>}

        {!submitted && dog.status === 'available' && user && user.role === 'adopter' && (
          <>
            {!showForm ? (
              <button className="btn btn-primary" onClick={() => setShowForm(true)}>Apply to Adopt</button>
            ) : (
              <form onSubmit={handleApply} className="adopt-form">
                <textarea placeholder="Why do you want to adopt this dog?" value={form.message}
                  onChange={e => setForm({ ...form, message: e.target.value })} required />
                <textarea placeholder="Describe your living situation" value={form.living_situation}
                  onChange={e => setForm({ ...form, living_situation: e.target.value })} />
                <textarea placeholder="Your experience with dogs" value={form.experience}
                  onChange={e => setForm({ ...form, experience: e.target.value })} />
                <button type="submit" className="btn btn-primary">Submit Application</button>
              </form>
            )}
          </>
        )}

        {!user && dog.status === 'available' && (
          <p><a onClick={() => navigate('/login')}>Log in</a> to apply for adoption.</p>
        )}
      </div>
    </div>
  );
}
