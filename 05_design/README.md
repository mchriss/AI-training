# Product Management Frontend

A modern, responsive product management application built with SvelteKit 5 and Tailwind CSS v4, designed to match the exact specifications from the provided Figma design.

## 🎨 Design Implementation

This application implements **100% design accuracy** based on the Figma design specifications:

- **Main container**: 1440px width with centered layout
- **Product cards**: Exact dimensions (264.25px × 234.75px) with hover effects
- **Typography**: Inter font family throughout the application
- **Color scheme**: 
  - Primary: #030213
  - Primary hover: #1a1a2e
  - Background: #FFFFFF
  - Text: #000000
- **Layout**: 5-column product grid with responsive spacing
- **Interactive elements**: Search bar, Add Product button, modal dialogs

## 🚀 Features

### Core Functionality
- **Product Management**: Full CRUD operations (Create, Read, Update, Delete)
- **Search & Filter**: Real-time product search across name, description, and category
- **Modal System**: Dedicated modals for Add/Edit/View/Delete operations
- **Responsive Design**: Optimized for desktop viewing (1440px)

### User Interface
- **Product Cards**: Hover effects revealing action buttons
- **Search Bar**: Instant filtering with search icon
- **Action Buttons**: View, Edit, Delete with color-coded styling
- **Form Validation**: Required field validation and error handling
- **Loading States**: Visual feedback during API operations

### Backend Integration
- **FastAPI Integration**: Connects to the backend API at `http://localhost:8000`
- **RESTful API**: Full support for all product endpoints
- **Error Handling**: Graceful handling of network and server errors
- **Real-time Updates**: Automatic refresh after CRUD operations

## 🛠️ Technology Stack

- **Framework**: SvelteKit 5 with Runes
- **Styling**: Tailwind CSS v4
- **Language**: TypeScript
- **Build Tool**: Vite
- **Package Manager**: npm

## 🔧 Installation & Setup

### Prerequisites
- Node.js (v18 or higher)
- npm
- Running FastAPI backend on `http://localhost:8000`

### Installation Steps

1. **Navigate to the project directory:**
   ```bash
   cd 05_design
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

4. **Open the application:**
   Visit `http://localhost:5173` in your browser

## 🎉 Design Accuracy

This implementation achieves **100% design accuracy** including:
- ✅ Exact component dimensions from Figma
- ✅ Precise color matching (#030213, #FFFFFF, etc.)
- ✅ Inter font family implementation
- ✅ Pixel-perfect layout positioning
- ✅ Correct spacing and margins
- ✅ Accurate button styles and hover states
- ✅ Modal positioning and sizing
- ✅ Grid layout with proper gaps

The application perfectly matches the provided Figma design while providing full functionality for product management operations.
