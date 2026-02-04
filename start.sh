#!/bin/bash

echo "🍕 Starting Food Delivery App..."
echo ""

# Function to check if a port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo "⚠️  Port $1 is already in use"
        return 1
    else
        return 0
    fi
}

# Start backend
echo "🔧 Starting Backend Server..."
cd backend
if check_port 8000; then
    python main.py &
    BACKEND_PID=$!
    echo "✅ Backend started on http://localhost:8000 (PID: $BACKEND_PID)"
else
    echo "❌ Backend port 8000 is busy"
fi

# Wait a moment for backend to start
sleep 3

# Start frontend
echo "🎨 Starting Frontend Server..."
cd ../frontend

# Check if port 3000 is available, otherwise use 3001
if check_port 3000; then
    npm start &
    FRONTEND_PID=$!
    echo "✅ Frontend started on http://localhost:3000 (PID: $FRONTEND_PID)"
elif check_port 3001; then
    PORT=3001 npm start &
    FRONTEND_PID=$!
    echo "✅ Frontend started on http://localhost:3001 (PID: $FRONTEND_PID)"
else
    echo "❌ Both ports 3000 and 3001 are busy"
fi

echo ""
echo "🚀 Food Delivery App is running!"
echo "📱 Frontend: http://localhost:3000 or http://localhost:3001"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all servers"

# Wait for user to stop
trap 'echo ""; echo "🛑 Stopping servers..."; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo "✅ All servers stopped"; exit' INT

# Keep script running
wait