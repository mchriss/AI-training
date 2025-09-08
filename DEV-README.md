# Product Manager - Full Stack Application

A modern full-stack product management application built with **FastAPI** (backend) and **Svelte** (frontend).

## 🚀 Quick Start

### Start Both Services
```bash
npm run dev
```
This starts both backend and frontend services simultaneously with color-coded output.

### Individual Services
```bash
# Start only backend
npm run dev:backend

# Start only frontend  
npm run dev:frontend
```

## 🔗 Service URLs

- **Frontend Application**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **API Redoc**: http://localhost:8000/redoc

## 📦 Project Structure

```
├── 03_python_fastapi_project/     # FastAPI Backend
│   ├── main.py                    # Main FastAPI application
│   ├── database.py                # Database models and setup
│   ├── config.py                  # Configuration settings
│   └── pyproject.toml             # Python dependencies
├── 04_market/                     # Svelte Frontend
│   ├── src/
│   │   ├── components/            # Svelte components
│   │   ├── services/              # API service layer
│   │   └── App.svelte             # Main app component
│   ├── package.json               # Frontend dependencies
│   └── vite.config.js             # Vite configuration
└── package.json                   # Root package.json for dev scripts
## 🛠️ Available Scripts

- `npm run dev` - Start both services with color-coded output (uses npx concurrently)
- `npm run dev:backend` - Start only the FastAPI backend
- `npm run dev:frontend` - Start only the Svelte frontend
- `npm run install:frontend` - Install frontend dependencies
- `npm run build` - Build frontend for production
- `npm start` - Alias for `npm run dev`

## ✨ Features

### Backend (FastAPI)
- ✅ RESTful API for product management
- ✅ SQLite database with SQLAlchemy ORM
- ✅ Automatic API documentation with Swagger UI
- ✅ CORS middleware for frontend integration
- ✅ Async/await support
- ✅ Pydantic models for data validation

### Frontend (Svelte)
- ✅ Modern, responsive UI design
- ✅ Product list with simplified view
- ✅ Detailed product pages
- ✅ Create, edit, and delete products
- ✅ Real-time API integration
- ✅ Accessibility features
- ✅ Mobile-friendly design

## 🎯 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products/` | Get all products |
| GET | `/products/{id}` | Get product by ID |
| POST | `/products/` | Create new product |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| GET | `/cart/` | Get all cart items (product_id, name, price, quantity) |
| POST | `/cart/` | Update cart with `{ product_id, delta }` (+1 add / -1 remove) |

### Cart Behavior

- Adding an item (`delta: 1`) decreases product `stock` by 1 and increases cart `quantity`.
- Removing an item (`delta: -1`) increases product `stock` by 1. When quantity reaches 0 the cart entry is removed.
- Product responses now include an `in_cart` field indicating how many units of that product are currently in the cart.

## 🧰 Prerequisites

- **Python 3.11+** with `uv` package manager
- **Node.js 18+** with npm
- **Git** for version control

## 🏗️ Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd product-manager
   ```

2. **Install frontend dependencies**
   ```bash
   npm run install:frontend
   ```

3. **Start development servers**
   ```bash
   npm run dev
   ```

   Note: This uses `npx concurrently` which will download concurrently automatically without installing it locally.

## 🎨 UI/UX Features

- **Clean, modern design** with dark theme
- **Responsive layout** that works on all devices
- **Intuitive navigation** between list and detail views
- **Visual feedback** for all user actions
- **Accessibility compliant** with ARIA labels and keyboard navigation
- **Stock status indicators** with color-coded badges

## 🔧 Technology Stack

### Backend
- **FastAPI** - Modern, fast web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Svelte** - Reactive web framework
- **Vite** - Fast build tool
- **Axios** - HTTP client
- **CSS3** - Modern styling

## 📝 License

MIT License - feel free to use this project for learning and development!
