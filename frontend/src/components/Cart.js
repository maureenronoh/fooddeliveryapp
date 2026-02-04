import React from 'react';

const Cart = ({ cart, updateCartItem, clearCart }) => {
  const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);

  return (
    <div className="cart">
      <h3>🛒 Cart ({cart.length})</h3>
      
      {cart.map(item => (
        <div key={item.id} className="cart-item">
          <div className="cart-item-info">
            <h4>{item.name}</h4>
            <div className="cart-item-price">
              ${item.price} each
            </div>
          </div>
          
          <div className="quantity-controls">
            <button 
              className="quantity-btn"
              onClick={() => updateCartItem(item.id, item.quantity - 1)}
            >
              -
            </button>
            <span className="quantity">{item.quantity}</span>
            <button 
              className="quantity-btn"
              onClick={() => updateCartItem(item.id, item.quantity + 1)}
            >
              +
            </button>
          </div>
        </div>
      ))}
      
      <div className="cart-total">
        <div className="total-amount">
          <span>Total:</span>
          <span>${total.toFixed(2)}</span>
        </div>
        
        <button 
          className="btn" 
          onClick={clearCart}
          style={{ width: '100%' }}
        >
          🗑️ Clear Cart
        </button>
      </div>
    </div>
  );
};

export default Cart;