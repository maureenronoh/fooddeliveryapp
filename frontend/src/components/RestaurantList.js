import React from 'react';
import { Link } from 'react-router-dom';

const RestaurantList = ({ restaurants }) => {
  return (
    <div>
      <div className="nav-buttons">
        <h2 style={{ color: 'white', fontSize: '2rem', marginBottom: '10px' }}>
          Discover Amazing Food 🍽️
        </h2>
        <Link to="/orders" className="btn btn-secondary">
          📋 View Orders
        </Link>
      </div>
      
      <div className="restaurants-grid">
        {restaurants.map(restaurant => (
          <Link 
            key={restaurant.id} 
            to={`/restaurant/${restaurant.id}`}
            style={{ textDecoration: 'none', color: 'inherit' }}
          >
            <div className="restaurant-card">
              {restaurant.image_url && (
                <img 
                  src={restaurant.image_url} 
                  alt={restaurant.name}
                  className="restaurant-image"
                />
              )}
              <div className="restaurant-info">
                <h3 className="restaurant-name">{restaurant.name}</h3>
                <p className="restaurant-description">{restaurant.description}</p>
                
                <div className="restaurant-meta">
                  <div className="rating">
                    ⭐ {restaurant.rating}
                  </div>
                  <div className="delivery-time">
                    🕒 {restaurant.delivery_time}
                  </div>
                </div>
                
                <div style={{ marginTop: '15px' }}>
                  <span className="cuisine-type">
                    {restaurant.cuisine_type}
                  </span>
                </div>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
};

export default RestaurantList;