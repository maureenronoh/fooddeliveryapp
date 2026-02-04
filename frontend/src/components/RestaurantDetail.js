import React from 'react';
import { useParams, Link } from 'react-router-dom';

const RestaurantDetail = ({ restaurants, addToCart, placeOrder }) => {
  const { id } = useParams();
  const restaurant = restaurants.find(r => r.id === id);

  if (!restaurant) {
    return (
      <div style={{ textAlign: 'center', color: 'white', padding: '50px' }}>
        <h2>Restaurant not found</h2>
        <Link to="/" className="btn">← Back to Restaurants</Link>
      </div>
    );
  }

  const groupedMenu = restaurant.menu.reduce((acc, item) => {
    if (!acc[item.category]) {
      acc[item.category] = [];
    }
    acc[item.category].push(item);
    return acc;
  }, {});

  return (
    <div>
      <div className="nav-buttons">
        <Link to="/" className="btn btn-secondary back-btn">
          ← Back to Restaurants
        </Link>
      </div>
      
      <div style={{ 
        background: 'white', 
        borderRadius: '20px', 
        padding: '30px', 
        marginBottom: '30px',
        boxShadow: '0 10px 30px rgba(0,0,0,0.1)'
      }}>
        {restaurant.image_url && (
          <img 
            src={restaurant.image_url} 
            alt={restaurant.name}
            style={{
              width: '100%',
              height: '200px',
              objectFit: 'cover',
              borderRadius: '15px',
              marginBottom: '20px'
            }}
          />
        )}
        
        <h2 style={{ color: '#333', fontSize: '2.5rem', marginBottom: '10px' }}>
          {restaurant.name}
        </h2>
        <p style={{ color: '#666', fontSize: '1.1rem', marginBottom: '20px' }}>
          {restaurant.description}
        </p>
        
        <div style={{ display: 'flex', gap: '30px', alignItems: 'center' }}>
          <div className="rating" style={{ fontSize: '1.2rem' }}>
            ⭐ {restaurant.rating}
          </div>
          <div className="delivery-time" style={{ fontSize: '1.1rem' }}>
            🕒 {restaurant.delivery_time}
          </div>
          <span className="cuisine-type" style={{ fontSize: '1rem' }}>
            {restaurant.cuisine_type}
          </span>
        </div>
      </div>

      {Object.entries(groupedMenu).map(([category, items]) => (
        <div key={category} style={{ marginBottom: '40px' }}>
          <h3 style={{ 
            color: 'white', 
            fontSize: '1.8rem', 
            marginBottom: '20px',
            textAlign: 'center',
            background: 'linear-gradient(135deg, #ff6b35, #f7931e)',
            padding: '15px',
            borderRadius: '15px'
          }}>
            {category}
          </h3>
          
          <div>
            {items.map(item => (
              <div key={item.id} className="menu-item">
                {item.image_url && (
                  <img 
                    src={item.image_url} 
                    alt={item.name}
                    className="menu-item-image"
                  />
                )}
                <div className="menu-item-info">
                  <h3>{item.name}</h3>
                  <p>{item.description}</p>
                </div>
                <div className="menu-item-actions">
                  <span className="price">${item.price}</span>
                  <button 
                    className="btn"
                    onClick={() => addToCart(item)}
                  >
                    Add to Cart
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      ))}

      <div style={{ 
        textAlign: 'center', 
        marginTop: '40px',
        background: 'white',
        padding: '30px',
        borderRadius: '20px',
        boxShadow: '0 10px 30px rgba(0,0,0,0.1)'
      }}>
        <button 
          className="btn btn-large"
          onClick={() => placeOrder(restaurant.id)}
          style={{ fontSize: '1.2rem', padding: '20px 40px' }}
        >
          🛒 Place Order
        </button>
      </div>
    </div>
  );
};

export default RestaurantDetail;