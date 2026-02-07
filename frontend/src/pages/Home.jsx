import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="home">
      <h1>Give a Romanian Street Dog a Forever Home</h1>
      <p>
        Every year, thousands of dogs in Romania end up on the streets or in overcrowded shelters.
        Browse our available dogs and start your adoption journey today.
      </p>
      <Link to="/dogs" className="btn btn-primary">Browse Available Dogs</Link>
    </div>
  );
}
