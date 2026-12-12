# patient-management-fastapi

🏥 Patient Management System API

A RESTful backend API built with FastAPI and Pydantic for managing patient records, calculating real-time BMI & health categories, and sorting patient data.
🔗 Live API Base URL: https://patient-management-fastapi-mlt4.onrender.com/
📖 Interactive Swagger Docs: https://patient-management-fastapi-mlt4.onrender.com/docs

🚀 Tech Stack

• Backend Framework: FastAPI (Python)
• Data Validation: Pydantic (with custom computed fields for BMI & health category)
• Cloud Deployment: Render

📌 API Endpoints


Method	Endpoint	Description
GET
	/	Welcome message & API health check
GET
	/about	Overview of the application
GET
	/view	Retrieve all patient records
GET
	/view/{patient_id}	Retrieve a specific patient by ID (e.g., P001)
GET
	/sort	Sort patients by height, weight, or bmi (ascending / descending)
POST
	/add	Add a new patient record with automatic BMI calculation
PUT
	/edit/{patient_id}	Update existing patient details


💻 Run Locally

bash
# Clone the repository
git clone https://github.com/sec24ci007-sketch/patient-management-fastapi.git
cd patient-management-fastapi

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
uvicorn main:app --reload
Use code with caution.
Once running, open http://127.0.0.1:8000/docs in your browser.
