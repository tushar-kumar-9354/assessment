# KPA Form Data Backend API

## Project Description

This project serves as the backend for the KPA Form Data application. It is developed to fulfill the backend assignment, implementing key APIs to handle form submissions and data retrieval. The backend is built to integrate with a Flutter frontend and uses a PostgreSQL database for data persistence.

## Key Features

The following APIs have been implemented from the provided SwaggerHub documentation:

* **`POST /api/forms/wheel-specifications`**: This endpoint handles the submission of ICF Wheel Specification forms. It validates incoming data, saves it to a PostgreSQL database, and returns a success response.
* **`GET /api/forms/wheel-specifications/{formNumber}`**: (Planned/Implemented) This endpoint retrieves a specific wheel specification record from the database using its unique `formNumber`.

## Technologies Used

* **Backend Framework**: Python FastAPI
* **Database**: PostgreSQL
* **ORM**: SQLAlchemy
* **Dependency Management**: `pip` / `virtualenv`
* **Web Server**: Uvicorn

## Prerequisites

Before you begin, ensure you have the following installed:

* **Python 3.8+**
* **PostgreSQL**
* **`pip`**

## Setup Instructions

Follow these steps to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
#
 https://github.com/tushar-kumar-9354/assessment.git
cd <your-repository-name>

# In app/database.py
DATABASE_URL = "postgresql+asyncpg://user:password@host:port/dbname"

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
pip install -r requirements.txt

uvicorn app.main:app --reload

{
  "formNumber": "string",
  "submittedBy": "string",
  "submittedDate": "2025-08-06T12:00:00Z",
  "fields": {
    "Tread Diameter (New)": "string",
    "Last Shop Issue Size (Dia.)": "string",
    "Condemning Dia.": "string",
    "Wheel Gauge (IFD)": "string"
  }
### 2. for flutter 
first download it and then add path and then run
flutter run -d chrome  inside KPA-ERP-FE direvtory# assessment
