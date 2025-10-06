# Hugging Face Chat Model Demo

This demo uses a Hugging Face chat model as the backend with FastAPI, providing an interface through a Streamlit frontend. This entire application can be easily deployed using Docker Compose.

## Features

- Conversational AI using a Hugging Face model 
- Backend powered by FastAPI
- Interactive frontend built with Streamlit
- Deployable with Docker Compose for easy setup

## Requirements

Make sure you have the following installed:

- Docker 

## Setup

   git clone https://github.com/N-ls/hugging-face-chat-model-demo.git
   
   cd hugging-face-chat-model-demo
   
   Run docker compose up -d
   
   Open your browser and go to: http://localhost:8501/

## Troubleshooting 

   The chat model takes some time to load. 
   Go to Docker Desktop => Containers => open backend log
   The log file should show:
   INFO:     Application startup complete.

## Future Improvements

- Clean up resources if needed when the app is shutting down
- Show a progress display that the model is still loading at startup 
- The full capacity of the chat model is not jet utilized.
- Slim down the Docker images by only loading what's needed.
