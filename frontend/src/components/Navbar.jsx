import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Navbar() {
  const { user, logout } = useAuth();

  return (
    <nav className="navbar">
      <Link to="/" className="nav-brand">Romanian Dog Shelter</Link>
      <div className="nav-links">
        <Link to="/dogs">Browse Dogs</Link>
        {user ? (
          <>
            <Link to="/my-applications">My Applications</Link>
            <Link to="/notifications">Notifications</Link>
            {user.role === 'staff' && <Link to="/applications">Review Apps</Link>}
            <span className="nav-user">{user.name}</span>
            <button onClick={logout} className="btn-link">Logout</button>
          </>
        ) : (
          <>
            <Link to="/login">Login</Link>
            <Link to="/register">Register</Link>
          </>
        )}
      </div>
    </nav>
  );
}
