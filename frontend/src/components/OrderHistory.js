import React from 'react';
import { Link } from 'react-router-dom';

const OrderHistory = ({ orders }) => {
  return (
    <div>
      <div className="nav-buttons">
        <Link to="/" className="btn btn-secondary back-btn">
          ← Back to Restaurants
        </Link>
      </div>
      
      <h2 style={{ color: 'white', fontSize: '2rem', marginBottom: '30px', textAlign: 'center' }}>
        📋 Order History
      </h2>
      
      {orders.length === 0 ? (
        <div className="order-card" style={{ textAlign: 'center', padding: '50px' }}>
          <h3 style={{ color: '#666', marginBottom: '20px' }}>No orders yet</h3>
          <p style={{ color: '#999', marginBottom: '30px' }}>
            Start by ordering from one of our amazing restaurants!
          </p>
          <Link to="/" className="btn">
            🍽️ Browse Restaurants
          </Link>
        </div>
      ) : (
        <div>
          {orders.map(order => (
            <div key={order.id} className="order-card">
              <div className="order-header">
                <div>
                  <div className="order-id">
                    Order #{order.id.slice(0, 8)}
                  </div>
                  <div className="order-date">
                    📅 {new Date(order.created_at).toLocaleDateString()} at{' '}
                    {new Date(order.created_at).toLocaleTimeString()}
                  </div>
                </div>
                
                <div style={{ textAlign: 'right' }}>
                  <div className={`order-status ${order.status === 'pending' ? 'status-pending' : 'status-completed'}`}>
                    {order.status === 'pending' ? '⏳ Pending' : '✅ Completed'}
                  </div>
                  <div className="order-total" style={{ marginTop: '10px' }}>
                    Total: ${order.total.toFixed(2)}
                  </div>
                </div>
              </div>
              
              <div className="order-items">
                <h4 style={{ color: '#333', marginBottom: '10px' }}>Items:</h4>
                {order.items.map((item, index) => (
                  <div key={index} className="order-item">
                    <span>
                      {item.quantity}x {item.name}
                    </span>
                    <span>
                      ${(item.price * item.quantity).toFixed(2)}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default OrderHistory;