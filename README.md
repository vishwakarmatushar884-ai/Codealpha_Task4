# ConnectHub — Real-Time Communication & Collaboration Platform

> "Collaborate, communicate, and create in real time."

A full-stack Zoom + Microsoft Teams-style platform built as a portfolio/internship project using Django, WebRTC, and WebSockets.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 4.x + Django REST Framework |
| Real-Time | Django Channels + WebSockets |
| Video | WebRTC (peer-to-peer) |
| Auth | JWT (djangorestframework-simplejwt) |
| Database | SQLite3 |
| Frontend | HTML5, CSS3, Vanilla JS (ES6+) |
| ASGI Server | Daphne |

---

## Features

- **Multi-user Video Conferencing** — WebRTC peer-to-peer HD video/audio
- **Screen Sharing** — Share screen with all participants in real time
- **Real-Time Chat** — WebSocket chat with typing indicators and emoji
- **Collaborative Whiteboard** — Synchronized canvas with pencil, brush, shapes, undo/redo
- **File Sharing** — Upload & download PDF, DOCX, PPTX, XLSX, images, ZIP (50MB max)
- **Meeting Management** — Create, schedule, join, and track meetings with history
- **User Auth** — Register, login, JWT refresh, change password, avatar upload
- **Dark Mode UI** — Fully responsive modern dark theme

---

## Quick Start

### 1. Install dependencies

```bash
pip install django djangorestframework django-channels channels-redis \
            djangorestframework-simplejwt django-cors-headers Pillow daphne
```

### 2. Run migrations

```bash
cd connecthub
python manage.py migrate
```

### 3. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 4. Start the server

```bash
daphne -b 0.0.0.0 -p 8000 connecthub.asgi:application
```

Or use Django's dev server (no WebSocket support):
```bash
python manage.py runserver
```

### 5. Open in browser

```
http://localhost:8000/
```

---

## Project Structure

```
connecthub/
├── connecthub/          # Django project config
│   ├── settings.py      # All settings (JWT, Channels, security)
│   ├── urls.py          # URL routing
│   ├── asgi.py          # ASGI + WebSocket routing
│   └── middleware.py    # JWT WebSocket auth middleware
├── accounts/            # User auth app
│   ├── models.py        # Custom User model
│   ├── serializers.py   # Register, login, profile serializers
│   ├── views.py         # Auth API views
│   └── urls.py
├── meetings/            # Meeting management app
│   ├── models.py        # Meeting + ParticipantLog models
│   ├── consumers.py     # WebRTC signaling WebSocket consumer
│   ├── views.py         # Meeting CRUD + join/leave APIs
│   └── routing.py
├── chat/                # Real-time chat app
│   ├── models.py        # Message model
│   ├── consumers.py     # Chat WebSocket consumer (typing, messages)
│   └── routing.py
├── files/               # File sharing app
│   ├── models.py        # SharedFile model with validation
│   ├── views.py         # Upload/download/delete APIs
│   └── serializers.py
├── whiteboard/          # Collaborative whiteboard app
│   ├── models.py        # WhiteboardAction model
│   ├── consumers.py     # Sync whiteboard WebSocket consumer
│   └── routing.py
├── templates/           # All HTML pages
│   ├── index.html       # Landing page
│   ├── login.html       # Login
│   ├── register.html    # Registration
│   ├── base.html        # Sidebar layout base
│   ├── dashboard.html   # User dashboard
│   ├── meeting_room.html # Video + chat + screen share
│   ├── whiteboard.html  # Collaborative canvas
│   ├── profile.html     # Profile & security settings
│   ├── files.html       # File manager
│   └── history.html     # Meeting history
└── static/
    ├── css/main.css     # Dark theme design system
    └── js/app.js        # Auth helpers, API client, toasts
```

---

## API Reference

### Auth
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Create account |
| POST | `/api/auth/login/` | Login → JWT tokens |
| POST | `/api/auth/logout/` | Blacklist refresh token |
| POST | `/api/auth/token/refresh/` | Refresh access token |
| GET/PATCH | `/api/auth/profile/` | Get/update profile |
| POST | `/api/auth/change-password/` | Change password |

### Meetings
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | `/api/meetings/` | List/create meetings |
| GET/PUT/DELETE | `/api/meetings/<id>/` | Meeting detail |
| GET | `/api/meetings/room/<uuid>/` | Get by room ID |
| POST | `/api/meetings/room/<uuid>/join/` | Join meeting |
| POST | `/api/meetings/room/<uuid>/leave/` | Leave meeting |
| GET | `/api/meetings/upcoming/` | Upcoming meetings |
| GET | `/api/meetings/recent/` | Recent meetings |

### Files
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/files/` | List files |
| POST | `/api/files/upload/` | Upload file |
| GET | `/api/files/<id>/download/` | Download file |
| DELETE | `/api/files/<id>/delete/` | Delete file |

### WebSockets
| URL | Purpose |
|---|---|
| `ws/meeting/<room_id>/` | WebRTC signaling (offer/answer/ICE) |
| `ws/chat/<room_id>/` | Room chat messages + typing |
| `ws/whiteboard/<room_id>/` | Whiteboard draw/clear sync |

All WebSocket connections require `?token=<JWT_ACCESS_TOKEN>` query param.

---

## Security Implementation

- **JWT Authentication** — Access tokens (1h) + refresh tokens (7d) with blacklisting on logout
- **Password Hashing** — Django's PBKDF2-SHA256 algorithm
- **CSRF Protection** — Django middleware enabled
- **XSS Protection** — `SECURE_BROWSER_XSS_FILTER = True`
- **File Validation** — Extension whitelist + 50MB size limit
- **Rate Limiting** — DRF throttling: 100/hour anon, 1000/hour authenticated
- **WebRTC Encryption** — DTLS-SRTP (enforced by browser)
- **Permission Checks** — All API endpoints require authentication

---

## Development Phases Completed

- ✅ Phase 1: Project Setup & Architecture
- ✅ Phase 2: Database Models (User, Meeting, Message, SharedFile, WhiteboardAction)
- ✅ Phase 3: JWT Authentication System
- ✅ Phase 4: REST APIs (auth, meetings, files)
- ✅ Phase 5: WebSocket Setup (Django Channels, InMemoryChannelLayer)
- ✅ Phase 6: WebRTC Video Calling (offer/answer/ICE signaling)
- ✅ Phase 7: Screen Sharing (getDisplayMedia + track replacement)
- ✅ Phase 8: Real-Time Chat (typing indicators, emoji, history)
- ✅ Phase 9: File Sharing (upload, download, delete, drag-and-drop)
- ✅ Phase 10: Collaborative Whiteboard (pencil, brush, shapes, undo/redo, sync)
- ✅ Phase 11: Frontend (9 pages, dark mode, responsive)
- ✅ Phase 12: Security (JWT, CSRF, XSS, rate limiting, file validation)

---

## Production Notes

For production deployment:
1. Replace `InMemoryChannelLayer` with Redis channel layer
2. Set `DEBUG = False` and configure `ALLOWED_HOSTS`
3. Use PostgreSQL instead of SQLite
4. Set `SECRET_KEY` from environment variable
5. Add HTTPS / WSS (required for WebRTC in browsers)
6. Use Nginx + Daphne for serving
