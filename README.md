# 💬 Chatbot Interface with Streamlit

A modern, interactive chatbot interface built with Streamlit featuring multiple personalities, real-time chat, and a clean UI.

## ✨ Features

- **Real-time Chat Interface**: Smooth, responsive chat experience
- **Multiple Bot Personalities**: Choose from Friendly, Professional, Humorous, or Technical
- **Chat History Management**: Keep track of all conversations with timestamps
- **Customizable Settings**: Adjust response delays and bot behavior
- **Chat Statistics**: View message counts and conversation metrics
- **Modern UI**: Clean, professional design with custom styling
- **Session Persistence**: Chat history maintained during the session

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /vercel/sandbox
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the Streamlit app with:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

## 📖 Usage

1. **Start Chatting**: Type your message in the input box at the bottom of the page
2. **Choose Personality**: Use the sidebar to select different bot personalities
3. **Adjust Settings**: Modify response delay to simulate thinking time
4. **View Statistics**: Check the sidebar for chat statistics
5. **Clear History**: Click the "Clear Chat History" button to start fresh

## 🎨 Bot Personalities

- **Friendly**: Warm, engaging, and conversational
- **Professional**: Formal, business-like responses
- **Humorous**: Fun, playful, and entertaining
- **Technical**: Detailed, technical, and precise

## 🛠️ Customization

### Modifying Bot Responses

Edit the `generate_response()` function in `app.py` to customize bot responses:

```python
def generate_response(user_input, personality):
    # Add your custom response logic here
    pass
```

### Integrating AI APIs

To connect with AI services (OpenAI, Anthropic, etc.), add the API client to `requirements.txt` and modify the response generation:

```python
# Example with OpenAI
import openai

def generate_response(user_input, personality):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": user_input}]
    )
    return response.choices[0].message.content
```

### Styling

Modify the CSS in the `st.markdown()` section at the top of `app.py` to change colors, fonts, and layout.

## 📁 Project Structure

```
/vercel/sandbox/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🔧 Configuration

### Environment Variables

For production deployments with API keys:

```bash
export OPENAI_API_KEY="your-api-key"
export BOT_NAME="Your Bot Name"
```

### Streamlit Configuration

Create a `.streamlit/config.toml` file for advanced configuration:

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#f5f5f5"
secondaryBackgroundColor = "#ffffff"
textColor = "#262730"
font = "sans serif"

[server]
port = 8501
enableCORS = false
```

## 🚀 Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy!

### Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t chatbot-app .
docker run -p 8501:8501 chatbot-app
```

## 🤝 Contributing

Feel free to fork this project and customize it for your needs!

## 📝 License

This project is open source and available under the MIT License.

## 🐛 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Module Not Found
```bash
pip install --upgrade -r requirements.txt
```

### Browser Doesn't Open Automatically
Manually navigate to `http://localhost:8501`

## 📞 Support

For issues or questions, please check the [Streamlit documentation](https://docs.streamlit.io).

---

**Built with ❤️ using Streamlit**
