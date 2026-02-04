# 🍕 Food Delivery App

A modern, full-stack food delivery application built with **Python FastAPI** backend and **React** frontend. Features user authentication, multiple restaurants, extensive menus, and a beautiful modern UI.

![Food Delivery App](https://images.unsplash.com/photo-1565299624946-b28f40a0ca4b?w=800&h=400&fit=crop)

## ✨ Features

- 🔐 **User Authentication** - Login/Register with JWT tokens
- 🍽️ **6 Different Restaurants** - Italian, American, Japanese, Mexican, Thai cuisines
- 📱 **Responsive Design** - Works perfectly on desktop and mobile
- 🛒 **Shopping Cart** - Add/remove items with quantity controls
- 📋 **Order History** - Track your past orders with status
- 🎨 **Modern UI** - Beautiful gradients, cards, and animations
- 🖼️ **Food Images** - High-quality images for restaurants and menu items

## 🏗️ Project Structure

```
food-delivery-app/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # Main application file
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── public/            # Static files
│   ├── src/               # React source code
│   │   ├── components/    # React components
│   │   ├── services/      # API services
│   │   ├── App.js         # Main App component
│   │   └── index.css      # Global styles
│   └── package.json       # Node.js dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python main.py
```

The backend will run on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

The frontend will run on `http://localhost:3000` (or `http://localhost:3001` if 3000 is busy)

## 🍽️ Demo Account

Use these credentials to test the app:
- **Email**: `demo@example.com`
- **Password**: `password123`

## 🏪 Available Restaurants

1. **🍕 Pizza Palace** - Authentic Italian pizzas
2. **🍔 Burger Barn** - Gourmet burgers and fries
3. **🍣 Sushi Zen** - Fresh sushi and Japanese cuisine
4. **🌮 Taco Fiesta** - Authentic Mexican flavors
5. **🍜 Thai Garden** - Aromatic Thai dishes
6. **🍝 Pasta Corner** - Homemade Italian pasta

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **JWT** - Authentication tokens
- **Uvicorn** - ASGI server

### Frontend
- **React** - UI library
- **React Router** - Navigation
- **Axios** - HTTP client
- **CSS3** - Modern styling with gradients and animations

## 📱 Screenshots

### Login Page
Beautiful authentication with gradient background and modern form design.

### Restaurant List
Grid layout showcasing restaurants with ratings, delivery times, and cuisine types.

### Menu Details
Categorized menu items with images, descriptions, and easy add-to-cart functionality.

### Shopping Cart
Floating cart with quantity controls and real-time total calculation.

## 🔧 API Endpoints

### Authentication
- `POST /register` - Create new user account
- `POST /login` - User login

### Restaurants
- `GET /restaurants` - Get all restaurants
- `GET /restaurants/{id}` - Get specific restaurant with menu

### Orders
- `POST /orders` - Place new order
- `GET /orders` - Get user's order history

## 🎨 Design Features

- **Modern Gradients** - Beautiful color transitions
- **Card-based Layout** - Clean, organized content
- **Hover Effects** - Interactive elements with smooth transitions
- **Responsive Grid** - Adapts to different screen sizes
- **Professional Typography** - Easy-to-read fonts and spacing
- **Loading States** - Smooth user experience with loading indicators

## 🚀 Deployment

### Backend Deployment
The FastAPI backend can be deployed to:
- Heroku
- Railway
- DigitalOcean
- AWS EC2

### Frontend Deployment
The React frontend can be deployed to:
- Netlify
- Vercel
- GitHub Pages
- AWS S3

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Food images from [Unsplash](https://unsplash.com)
- Icons and emojis for enhanced UI
- Modern web design principles

---

**Made with ❤️ and lots of ☕**