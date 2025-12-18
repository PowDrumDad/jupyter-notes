#!/bin/bash
# ============================================================================
#  Code & Cuisine Tutorial Launcher (Mac/Linux)
#  This script launches a specific episode as a standalone web application
#  using Voila.
# ============================================================================

echo ""
echo "  Welcome to the Code & Cuisine Tutorial Series!"
echo "==============================================="
echo ""

# --- Prompt for Episode Number ---
read -p "Enter the episode number to launch (1-11): " EPISODE_NUM

# --- Validate Input ---
if ! [[ "$EPISODE_NUM" =~ ^[0-9]+$ ]]; then
    echo "Invalid input. Please enter a number."
    read -p "Press Enter to exit..."
    exit 1
fi

if [ "$EPISODE_NUM" -lt 1 ] || [ "$EPISODE_NUM" -gt 11 ]; then
    echo "Invalid episode number. Please enter a number between 1 and 11."
    read -p "Press Enter to exit..."
    exit 1
fi

# --- Format Episode Number ---
# Add leading zero if number is less than 10
if [ "$EPISODE_NUM" -lt 10 ]; then
    FILENAME="0${EPISODE_NUM}"
else
    FILENAME="${EPISODE_NUM}"
fi

# --- Find Notebook File ---
NOTEBOOK_PATH=$(find code-cuisine-tutorial/episodes -name "${FILENAME}_*.ipynb" -print -quit)

if [ -z "$NOTEBOOK_PATH" ]; then
    echo "Episode ${EPISODE_NUM} not found. Please check the number and try again."
    read -p "Press Enter to exit..."
    exit 1
fi

echo ""
echo "Launching Episode ${EPISODE_NUM}..."
echo "Please wait for the server to start. Your web browser will open automatically."
echo ""

# --- Activate Virtual Environment and Launch Voila ---
# Check if virtual environment exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
elif [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Warning: Virtual environment not found. Using system Python."
fi

# Launch Voila
voila "$NOTEBOOK_PATH" --no-browser &
VOILA_PID=$!

# Wait a moment for server to start
sleep 3

# Open browser (try multiple browsers)
if command -v open &> /dev/null; then
    # macOS
    open "http://localhost:8866"
elif command -v xdg-open &> /dev/null; then
    # Linux
    xdg-open "http://localhost:8866"
elif command -v python3 &> /dev/null; then
    # Fallback: use Python
    python3 -m webbrowser "http://localhost:8866"
else
    echo "Please open your browser and navigate to: http://localhost:8866"
fi

# Wait for Voila process
wait $VOILA_PID

echo ""
echo "Tutorial server has been shut down."
read -p "Press Enter to exit..."
