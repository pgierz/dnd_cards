# D&D Playing Card Generator

A beautiful Flask web application that generates playing-card sized stat blocks for D&D 5e spells and monsters using the D&D 5e SRD API. Features a modern Bootstrap UI with interactive components and Docker support.

## ✨ Features

- 🎴 **Playing card sized format** (2.5" x 3.5") - perfect for printing
- ✨ **Beautiful spell cards** with blue theme and modern styling
- 🐉 **Monster stat blocks** with classic D&D styling and complete stats
- 📄 **PDF downloads** - print-ready with proper dimensions
- 🔍 **Smart search** with real-time results and loading states
- 📱 **Responsive Bootstrap UI** with smooth animations
- 🐳 **Docker support** for easy deployment
- ⚡ **Interactive components** with loading spinners and alerts
- 🎨 **Modern design** with gradients, shadows, and hover effects

## 🚀 Quick Start

### Using Pixi (Recommended for Development)

1. Install dependencies:
   ```bash
   pixi install
   ```

2. Run the application:
   ```bash
   pixi run run
   ```

3. Open your browser to `http://localhost:5000`

### Using Docker (Recommended for Production)

1. Build the Docker image:
   ```bash
   docker build -t dnd-cards .
   ```

2. Run the container:
   ```bash
   docker run -p 5000:5000 dnd-cards
   ```

3. Open your browser to `http://localhost:5000`

### Using Python directly

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python app.py
   ```

## 🎮 Usage

### Web Interface
- **Home page**: Browse example cards and use the interactive search
- **Smart search**: Type to find spells or monsters with live results
- **Card viewing**: Click any card name to view it with beautiful styling
- **PDF generation**: Click PDF buttons to download print-ready cards

### Direct URLs
- **Spell cards**: `http://localhost:5000/spell/{spell-index}`
- **Monster cards**: `http://localhost:5000/monster/{monster-index}`
- **PDF downloads**: Add `/pdf` to any card URL

### Examples
- **View Fireball spell**: `http://localhost:5000/spell/fireball`
- **Download Goblin PDF**: `http://localhost:5000/monster/goblin/pdf`
- **Search for "fire" spells**: Use the search box on the home page

## 🎨 UI Features

The application now includes a modern Bootstrap 5 interface with:

- **Responsive navbar** with smooth scrolling navigation
- **Hero section** with feature highlights and icons
- **Interactive search** with loading states and animated results
- **Card grid layout** with hover effects and smooth transitions
- **Modern buttons** with gradients and shadow effects
- **Alert system** for user feedback and error handling
- **Smooth animations** and transitions throughout

## 📏 Card Dimensions

Cards are designed for standard playing card size (2.5" × 3.5") and optimized for home printing. The web interface shows cards at actual size for preview.

## 🐳 Docker Details

The Docker setup includes:
- **Multi-stage build** for production optimization
- **Non-root user** for security
- **System dependencies** for WeasyPrint PDF generation
- **Proper port exposure** and environment configuration

## 🔧 Development

### Project Structure
```
dnd_cards/
├── app.py                 # Main Flask application with API routes
├── templates/
│   ├── index.html        # Bootstrap home page with search
│   ├── spell_card.html   # Spell card template with blue theme
│   └── monster_card.html # Monster card template with brown theme
├── Dockerfile            # Multi-stage Docker build
├── requirements.txt      # Python dependencies
├── pixi.toml            # Pixi project configuration
└── README.md            # This file
```

### Available Commands
```bash
pixi run run          # Start development server
pixi run test         # Test API connectivity
docker build -t dnd-cards .     # Build Docker image
docker run -p 5000:5000 dnd-cards  # Run container
```

## 🌐 API Source

This application uses the free [D&D 5e SRD API](https://www.dnd5eapi.co/) which provides official System Reference Document content. All data is fetched in real-time from their endpoints.

## 📋 Requirements

- **Python 3.11+**
- **Flask 3.1+**
- **WeasyPrint** for PDF generation
- **Requests** for API calls
- **System dependencies** for PDF generation (included in Docker)

## 🤝 Contributing

Feel free to submit issues and enhancement requests! The codebase is designed to be easily extensible for additional D&D content types.
