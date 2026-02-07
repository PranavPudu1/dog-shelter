import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import Dogs from './pages/Dogs';
import DogDetail from './pages/DogDetail';
import MyApplications from './pages/MyApplications';
import Notifications from './pages/Notifications';
import ReviewApplications from './pages/ReviewApplications';
import './App.css';

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Navbar />
        <main className="container">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/dogs" element={<Dogs />} />
            <Route path="/dogs/:id" element={<DogDetail />} />
            <Route path="/my-applications" element={<MyApplications />} />
            <Route path="/notifications" element={<Notifications />} />
            <Route path="/applications" element={<ReviewApplications />} />
          </Routes>
        </main>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;
