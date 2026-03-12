import streamlit as st

# --- Expanded chatbot responses ---
responses = {
    # Greetings
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! How can I assist you?",
    "hey": "Hey! What can I do for you today?",
    "good morning": "Good morning! How are you?",
    "good afternoon": "Good afternoon! How’s your day going?",
    
    # Polite conversation
    "how are you": "I’m just a bot, but I’m doing great! How about you?",
    "i am fine": "Glad to hear that! How can I assist you today?",
    "thank you": "You're welcome!",
    "thanks": "No problem! Happy to help.",
    "bye": "Goodbye! Have a great day!",
    "goodbye": "See you later! Take care!",
    
    # AI/ML questions
    "what is ai": "AI stands for Artificial Intelligence. It allows machines to simulate human intelligence.",
    "what is artificial intelligence": "Artificial Intelligence (AI) enables computers to perform tasks that normally require human intelligence.",
    "what is machine learning": "Machine learning is a subset of AI that allows systems to learn from data and improve over time.",
    "what is deep learning": "Deep learning is a branch of machine learning using neural networks with multiple layers to model complex patterns.",
    "what is supervised learning": "Supervised learning is a type of ML where the model learns from labeled data to make predictions.",
    "what is unsupervised learning": "Unsupervised learning is ML that finds hidden patterns in data without labeled examples.",
    "what is reinforcement learning": "Reinforcement learning is a type of ML where agents learn by receiving rewards or penalties from the environment."
}

# --- Streamlit UI ---
st.title("AIML Course Chatbot")
st.markdown("Ask me anything about AI, ML, or greetings. Type 'exit' to stop.")

# Input from user
user_input = st.text_input("You:")

if user_input:
    if user_input.lower() == "exit":
        st.success("Chat ended. Thanks for visiting!")
    else:
        # Match input in lowercase
        reply = responses.get(user_input.lower(), "Sorry, I don't understand that yet.")
        st.write(reply)