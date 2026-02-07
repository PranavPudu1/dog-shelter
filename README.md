# Romanian Dog Shelter Adoption Platform

A full-stack web application built to streamline the intake and adoption process for a dog shelter in Romania.

> **Note:** This repository contains an early MVP and architectural mockup of the platform — not the complete production codebase. It represents the initial prototype I built on-site to validate the core adoption workflow with shelter staff and adopters. The full version includes additional features (medical intake tracking, photo uploads, multi-language support, email notifications) that are not reflected here.

## The Story

In 2024, I flew to Romania to volunteer at a dog shelter. Romania has one of the largest stray dog populations in Europe — thousands of dogs live on the streets or end up in overcrowded public shelters with limited resources. During my time there, I saw firsthand how chaotic the adoption process was: paper forms getting lost, adopters with no way to browse available dogs remotely, and staff juggling intake, medical records, and adoption applications all by hand.

I started building this platform on-site, working directly with shelter staff and prospective adopters to understand what they actually needed. The initial database schema was designed around the real workflows I observed — tracking each dog from street rescue through intake, medical assessment, and finally adoption. The UI went through multiple rounds of feedback from staff who needed something simple enough to use on a tablet between kennel rounds, and from adopters who wanted to browse dogs and submit applications from abroad before traveling to meet them.

I used AI tools throughout the design process (Claude for architecture decisions and code generation, Figma for UI mockups) and focused on keeping the platform aligned with the shelter's existing design language and workflows rather than over-engineering it.

## Features

- **Dog Browsing** — Grid view of all available dogs with filters by size, gender, and status
- **Dog Profiles** — Individual pages with breed, age, rescue backstory, special needs, and photos
- **Adoption Applications** — Logged-in adopters can apply directly from a dog's profile page
- **Application Review** — Staff dashboard to approve or reject applications, which automatically updates the dog's status and notifies the adopter
- **Notifications** — Real-time notification feed for adopters when their application status changes
- **Authentication** — JWT-based auth with role separation (adopter vs. staff)

## Architecture

The app follows a standard **client-server architecture** with a clear separation between the frontend and backend. Here's how the layers connect:

```
┌─────────────────────────────────────────────────────┐
│                    BROWSER                          │
│                                                     │
│  React App (Vite dev server, port 5173)             │
│  ┌─────────┐  ┌──────────┐  ┌───────────────────┐  │
│  │  Pages  │──│ Context  │──│ Axios API Service │  │
│  │ (UI)    │  │ (State)  │  │ (HTTP + JWT)      │  │
│  └─────────┘  └──────────┘  └────────┬──────────┘  │
└──────────────────────────────────────┼──────────────┘
                                       │ /api/* requests
                                       │ (Vite proxy in dev)
┌──────────────────────────────────────┼──────────────┐
│                 SERVER               │              │
│                                      ▼              │
│  Flask App (port 5000)                              │
│  ┌──────────────────────────────────────────────┐   │
│  │  Route Blueprints                            │   │
│  │  /api/auth  /api/dogs  /api/adoptions  ...   │   │
│  └──────────────────┬───────────────────────────┘   │
│                     │                               │
│  ┌──────────────────▼───────────────────────────┐   │
│  │  SQLAlchemy ORM (Models)                     │   │
│  │  User  Dog  AdoptionApplication  Notification│   │
│  └──────────────────┬───────────────────────────┘   │
│                     │                               │
│  ┌──────────────────▼───────────────────────────┐   │
│  │  Database                                    │   │
│  │  SQLite (dev) / PostgreSQL (prod)            │   │
│  └──────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

### How the layers work together

**Frontend (React)** — The user interface. React components render pages and forms. When a user does something (browses dogs, submits an application, logs in), the component calls the Axios API service, which sends an HTTP request to the backend. Auth state is managed in a React Context so every component knows if someone is logged in and what their role is.

**API Service (Axios)** — A thin HTTP client layer. It automatically attaches the JWT token from `localStorage` to every request header, so individual components don't need to worry about auth. In development, Vite's proxy forwards `/api/*` requests to Flask so the browser doesn't hit CORS issues.

**Backend (Flask)** — A REST API organized into Blueprints (one per resource: auth, dogs, adoptions, notifications). Each blueprint handles incoming requests, validates data, talks to the database through SQLAlchemy models, and returns JSON. Protected routes use `@jwt_required()` decorators that check the token before letting the request through.

**ORM (SQLAlchemy)** — Maps Python classes to database tables. Instead of writing raw SQL, routes interact with objects like `Dog.query.filter_by(status="available")`. Relationships between tables (a user has many applications, a dog has many applications) are defined once in the models and SQLAlchemy handles the joins.

**Database** — SQLite for local development (zero config, just a file), PostgreSQL for production (scales to thousands of concurrent users). The switch is a single environment variable (`DATABASE_URL`).

### Authentication flow

1. User registers or logs in → backend hashes the password with bcrypt, creates a JWT token, and sends it back
2. Frontend stores the token in `localStorage` and sets it on every subsequent API request via the Axios interceptor
3. Protected backend routes decode the token to identify the user and check their role (adopter vs. staff)
4. Token expires after 7 days → user logs in again

## Tech Stack

| Layer      | Technology                          | Why                                                    |
|------------|-------------------------------------|--------------------------------------------------------|
| Frontend   | React 19, React Router, Axios, Vite | Component-based UI, client-side routing, fast dev server |
| Backend    | Flask, Flask-SQLAlchemy, Flask-JWT   | Lightweight Python API, ORM for clean DB access         |
| Database   | SQLite (dev) / PostgreSQL (prod)    | Zero-config locally, production-grade when deployed     |
| Auth       | JWT tokens, bcrypt password hashing | Stateless auth, secure password storage                 |

## Deployment Plan

This is how the app would be deployed for production use at the shelter:

### Infrastructure

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│   Vercel /   │────▶│  Railway / Render │────▶│  PostgreSQL  │
│   Netlify    │     │  (Flask API)      │     │  (Railway /  │
│  (React SPA) │     │                   │     │   Supabase)  │
└──────────────┘     └──────────────────┘     └──────────────┘
     Frontend              Backend                Database
```

**Frontend** → Deploy to **Vercel** or **Netlify**. Run `npm run build` to produce a static `dist/` folder. Point the hosting provider at the `frontend/` directory. Set an environment variable so API requests point to the production backend URL instead of localhost.

**Backend** → Deploy to **Railway** or **Render**. Both support Python apps out of the box — just point at `run.py`. Set environment variables for `DATABASE_URL` (PostgreSQL connection string) and `JWT_SECRET_KEY` (a real random secret, not the dev default).

**Database** → Use **Railway's** built-in PostgreSQL add-on, or a managed instance on **Supabase** or **Neon**. Swap by changing the single `DATABASE_URL` env var — SQLAlchemy handles the rest since the ORM abstracts the database engine.

### Steps to go live

1. **Provision a PostgreSQL database** on Railway/Supabase — grab the connection string
2. **Deploy the Flask backend** to Railway/Render:
   - Set `DATABASE_URL` to the PostgreSQL connection string
   - Set `JWT_SECRET_KEY` to a secure random string
   - The app auto-creates tables on first startup via `db.create_all()`
   - Run `python seed.py` once to populate initial dog data
3. **Deploy the React frontend** to Vercel/Netlify:
   - Build command: `npm run build`
   - Output directory: `dist`
   - Set API base URL env var to the deployed backend URL
4. **Update Vite config / Axios** to use the production API URL instead of the dev proxy
5. **DNS** — point a custom domain (e.g., `adopt.romanianrescue.org`) at the frontend

### What would need to change for production

| Area            | Current (Dev)                    | Production                              |
|-----------------|----------------------------------|-----------------------------------------|
| Database        | SQLite file                      | Managed PostgreSQL                      |
| JWT secret      | Hardcoded `dev-secret`           | Random 64-char string in env var        |
| Passwords       | Already bcrypt-hashed            | No change needed                        |
| CORS            | Allow all origins                | Restrict to frontend domain only        |
| Debug mode      | `debug=True`                     | `debug=False`, use Gunicorn             |
| Photo storage   | Placeholder URLs                 | S3 / Cloudinary for real dog photos     |
| HTTPS           | Not needed locally               | Enforced via hosting provider           |

## Project Structure

```
dog-shelter/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app factory
│   │   ├── config.py            # Database + JWT config
│   │   ├── models/
│   │   │   ├── user.py          # User model (adopter/staff roles)
│   │   │   ├── dog.py           # Dog model (intake, status tracking)
│   │   │   ├── adoption.py      # Adoption application model
│   │   │   └── notification.py  # Notification model
│   │   └── routes/
│   │       ├── auth.py          # Register, login, current user
│   │       ├── dogs.py          # CRUD + filtering
│   │       ├── adoptions.py     # Submit, review, approve/reject
│   │       └── notifications.py # Fetch + mark as read
│   ├── seed.py                  # Populates 30 dogs + staff account
│   ├── run.py                   # Entry point
│   └── requirements.txt
└── frontend/
    └── src/
        ├── context/AuthContext.jsx   # Auth state management
        ├── components/Navbar.jsx     # Role-aware navigation
        ├── pages/
        │   ├── Home.jsx              # Landing page
        │   ├── Dogs.jsx              # Browsable dog grid
        │   ├── DogDetail.jsx         # Profile + adoption form
        │   ├── MyApplications.jsx    # Adopter's tracker
        │   ├── ReviewApplications.jsx # Staff review dashboard
        │   ├── Notifications.jsx     # Notification feed
        │   ├── Login.jsx
        │   └── Register.jsx
        └── services/api.js          # Axios instance with JWT interceptor
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+

### Backend

```bash
cd backend
pip install -r requirements.txt
python seed.py    # Creates 30 dogs + staff account
python run.py     # Starts Flask on http://localhost:5000
```

### Frontend

```bash
cd frontend
npm install
npm run dev       # Starts Vite on http://localhost:5173
```

### Demo Accounts

| Role    | Email              | Password |
|---------|--------------------|----------|
| Staff   | staff@shelter.com  | password |
| Adopter | (register your own) |          |

## API Endpoints

| Method | Endpoint                        | Auth     | Description                  |
|--------|---------------------------------|----------|------------------------------|
| POST   | `/api/auth/register`            | No       | Create account               |
| POST   | `/api/auth/login`               | No       | Get JWT token                |
| GET    | `/api/auth/me`                  | Yes      | Current user info            |
| GET    | `/api/dogs`                     | No       | List dogs (filterable)       |
| GET    | `/api/dogs/:id`                 | No       | Single dog detail            |
| POST   | `/api/dogs`                     | Staff    | Add a new dog                |
| POST   | `/api/adoptions`                | Adopter  | Submit application           |
| GET    | `/api/adoptions`                | Yes      | My applications              |
| GET    | `/api/adoptions/all`            | Staff    | All applications             |
| PUT    | `/api/adoptions/:id`            | Staff    | Approve/reject               |
| GET    | `/api/notifications`            | Yes      | My notifications             |
| PUT    | `/api/notifications/:id/read`   | Yes      | Mark as read                 |
