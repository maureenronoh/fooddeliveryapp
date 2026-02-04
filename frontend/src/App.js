import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import RestaurantList from './components/RestaurantList';
import RestaurantDetail from './components/RestaurantDetail';
import Cart from './components/Cart';
import OrderHistory from './components/OrderHistory';
import Login from './components/Login';
import api from './services/api';

function App() {
  const [restaurants, setRestaurants] = useState([]);
  const [cart, setCart] = useState([]);
  const [orders, setOrders] = useState([]);
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is already logged in
    const token = localStorage.getItem('token');
    const savedUser = localStorage.getItem('user');
    
    if (token && savedUser) {
      setUser(JSON.parse(savedUser));
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    }
    
    fetchRestaurants();
    setLoading(false);
  }, []);

  useEffect(() => {
    if (user) {
      fetchOrders();
    }
  }, [user]);

  const fetchRestaurants = async () => {
    try {
      const response = await api.get('/restaurants');
      setRestaurants(response.data);
    } catch (error) {
      console.error('Error fetching restaurants:', error);
    }
  };

  const fetchOrders = async () => {
    try {
      const response = await api.get('/orders');
      setOrders(response.data);
    } catch (error) {
      console.error('Error fetching orders:', error);
    }
  };

  const handleLogin = (userData) => {
    setUser(userData);
    api.defaults.headers.common['Authorization'] = `Bearer ${localStorage.getItem('token')}`;
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setCart([]);
    setOrders([]);
    delete api.defaults.headers.common['Authorization'];
  };

  const addToCart = (item) => {
    const existingItem = cart.find(cartItem => cartItem.id === item.id);
    if (existingItem) {
      setCart(cart.map(cartItem =>
        cartItem.id === item.id
          ? { ...cartItem, quantity: cartItem.quantity + 1 }
          : cartItem
      ));
    } else {
      setCart([...cart, { ...item, quantity: 1 }]);
    }
  };

  const updateCartItem = (itemId, quantity) => {
    if (quantity === 0) {
      setCart(cart.filter(item => item.id !== itemId));
    } else {
      setCart(cart.map(item =>
        item.id === itemId ? { ...item, quantity } : item
      ));
    }
  };

  const clearCart = () => {
    setCart([]);
  };

  const placeOrder = async (restaurantId) => {
    try {
      const orderData = {
        restaurant_id: restaurantId,
        items: cart.map(item => ({
          menu_item_id: item.id,
          quantity: item.quantity,
          name: item.name,
          price: item.price
        })),
        total: cart.reduce((sum, item) => sum + (item.price * item.quantity), 0)
      };

      await api.post('/orders', orderData);
      clearCart();
      fetchOrders();
      alert('Order placed successfully! 🎉');
    } catch (error) {
      console.error('Error placing order:', error);
      alert('Failed to place order');
    }
  };

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
      </div>
    );
  }

  if (!user) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <Router>
      <div className="app">
        <header className="header">
          <div className="header-content">
            <div className="logo">
              🍕 Food Delivery
            </div>
            <div className="user-info">
              <span className="welcome-text">Welcome, {user.name}!</span>
              <button className="logout-btn" onClick={handleLogout}>
                Logout
              </button>
            </div>
          </div>
        </header>
        
        <div className="container">
          <Routes>
            <Route 
              path="/" 
              element={
                <RestaurantList 
                  restaurants={restaurants} 
                />
              } 
            />
            <Route 
              path="/restaurant/:id" 
              element={
                <RestaurantDetail 
                  restaurants={restaurants}
                  addToCart={addToCart}
                  placeOrder={placeOrder}
                />
              } 
            />
            <Route 
              path="/orders" 
              element={<OrderHistory orders={orders} />} 
            />
          </Routes>
          
          {cart.length > 0 && (
            <Cart 
              cart={cart}
              updateCartItem={updateCartItem}
              clearCart={clearCart}
            />
          )}
        </div>
      </div>
    </Router>
  );
}

export default App;