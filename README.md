# 🛒 Smart Shop – AI-Powered E-Commerce Platform

Smart Shop is a **Django-based AI-powered e-commerce application** that demonstrates how modern artificial intelligence can enhance the online shopping experience.  
The system integrates **OpenAI services** to provide **product recommendations, smart search, virtual shopping assistant, and customer review summarization**.

---

## 🚀 Features

### 🤖 AI-Driven Capabilities
- **Product Recommendation Engine**
  - Analyzes user interactions and purchase history
  - Suggests products users are most likely to buy

- **Smart Search (Natural Language Search)**
  - Understands user intent (e.g., *“best laptop for students”*)
  - Supports synonyms and category-aware search

- **Virtual Shopping Assistant (Chatbot)**
  - AI chatbot to answer product questions
  - Provides details on specifications, availability, and alternatives
  - Toggle-based chatbot UI for better UX

- **Customer Review Summarization**
  - Summarizes customer reviews using AI
  - Highlights key **Pros**, **Cons**, and **Overall Sentiment**

---

## 🧱 Technology Stack

### Backend
- **Python 3.x**
- **Django (MTV Architecture)**
- **Django REST Framework**
- **MySQL**
- **OpenAI API**

### Frontend
- **HTML5**
- **Bootstrap 5**
- **JavaScript (Fetch API)**
- **Google Fonts (Poppins)**

### UI Theme
- **Primary Color:** `#1A3E6B`
- **Secondary Color:** `#AF9E28`

---

## 📂 Project Structure

smart_shop/
├── product_recommendations/
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── services/
│ │ ├── recommendation_service.py
│ │ ├── smart_search_service.py
│ │ ├── shopping_assistant_service.py
│ │ └── review_summary_service.py
│ └── management/
│ └── commands/
│ └── seed_data.py
├── templates/
│ ├── recommendations.html
│ └── product_detail.html
├── manage.py
└── requirements.txt


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/smart-shop.git
cd smart-shop
2️⃣ Create Virtual Environment
python -m venv venv
Activate:

Windows

venv\Scripts\activate
macOS / Linux

source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Configure Environment Variables
Create a .env file in the project root:

OPENAI_API_KEY=your_openai_api_key
Ensure .env is loaded in settings.py.

5️⃣ Database Setup
python manage.py makemigrations
python manage.py migrate
6️⃣ Seed Realistic Demo Data
python manage.py seed_data
This will create:

Users & profiles

Products & categories

User interactions & orders

Smart search queries

Product reviews (for AI summarization)

7️⃣ Run the Server
python manage.py runserver
Open:

http://127.0.0.1:8000/recommendations/
🔌 API Endpoints
Feature	Endpoint
Recommendations	/api/recommendations/
Smart Search	/api/smart-search/?q=your_query
Chatbot	/api/chatbot/
Review Summary	/api/products/<id>/review-summary/
🧪 Demo Scenarios
Search: “Affordable smartphones for students”

Chatbot: “Is this product available?”

Review Summary: Open any product detail page

Recommendations: Auto-generated based on interactions

🧠 Academic Use Case
This project demonstrates:

AI-driven personalization

Natural language processing in e-commerce

Integration of large language models in Django

Clean separation of concerns (MTV + Services)

📌 Future Enhancements
JWT authentication

Semantic search with embeddings

Multilingual chatbot

Analytics dashboard

Admin-triggered AI re-processing

👨‍💻 Author
Smart Shop – AI E-Commerce Project
Developed for academic and learning purposes.

📜 License
This project is for educational use only.


---

## ✅ What This README Covers

✔ Project overview  
✔ AI features explained  
✔ Setup steps  
✔ API documentation  
✔ Academic justification  
✔ Professional GitHub standard  

---

If you want, I can also:
- Add **screenshots section**
- Create **architecture diagram**
- Write **evaluation & conclusion**
- Optimize for **GitHub badges**

Just say 👍
