# NewtonX Professionals Prototype

This is a full-stack application prototype for the NewtonX take home challenge. It is for managing professional contacts with a Django REST backend and React Router frontend.   

## Project Overview

This application allows you to:
- Add new professionals with contact information, job details, and source tracking
- View all professionals in a paginated, filterable table
- Filter professionals by source (Direct, Internal, Partner)
- Manage professional data through a REST API (with a bulk endpoint available)

## Tech Stack

**Backend:**
- Python
- Django w/ REST Framework
- SQLite database

**Frontend:**
- React Router v7
- TanStack Table
- Tailwind CSS
- Vite

## Prerequisites
- Python 3.11 or higher
- Node.js 18 or higher
- npm

## Getting Started

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**

   ```bash
   python manage.py makemigrations
   ```
   ```bash
   python manage.py migrate
   ```
   
   This will create the database and populate it with 30 sample professionals.  Feel free to modify the migration file (api/migrations/0002_populate_sample_professionals.py) if you want to change the available data or remove it.

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   
   The backend API will be available at `http://localhost:8000`.

6. **Sample cURL requests to hit endpoints**

   **List all professionals:**
   ```bash
   curl http://localhost:8000/api/professionals
   ```

   **Create a new professional:**
   ```bash
   curl -X POST http://localhost:8000/api/professionals \
     -H "Content-Type: application/json" \
     -d '{
       "full_name": "Jane Smith",
       "email": "jane.smith@example.com",
       "phone": "15555550123",
       "job_title": "Senior Software Engineer",
       "company_name": "Tech Corp",
       "source": "direct"
     }'
   ```

   **Bulk create/update professionals:**
   ```bash
   curl -X POST http://localhost:8000/api/professionals/bulk \
     -H "Content-Type: application/json" \
     -d '[
       {
         "full_name": "John Doe",
         "email": "john.doe@example.com",
         "phone": "15555550124",
         "job_title": "Product Manager",
         "company_name": "Startup Inc",
         "source": "partner"
       },
       {
         "full_name": "Alice Johnson",
         "email": "alice.j@example.com",
         "phone": "15555550125",
         "job_title": "Data Scientist",
         "company_name": "Analytics Co",
         "source": "internal"
       }
     ]'
   ```
   
   **Note:** Valid source values are: `direct`, `partner`, `internal` and the phone or email must be unique.

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```
   
   The frontend application will be available at `http://localhost:5173`.  It will automatically route you to the /professionals page.

## Running the Application

1. **Start the backend** (in one terminal):
   ```bash
   cd backend
   .\venv\Scripts\Activate.ps1  # Windows
   # source venv/bin/activate    # macOS/Linux
   python manage.py runserver
   ```

2. **Start the frontend** (in another terminal):
   ```bash
   cd frontend
   npm run dev
   ```

3. **Open your browser** and navigate to `http://localhost:5173`

## API Endpoints

- `GET /api/professionals` - List all professionals
- `POST /api/professionals` - Create a new professional
- `POST /api/professionals/bulk` - Bulk create/update professionals

## Project Structure

```
newtonx-professionals-prototype/
├── backend/
│   ├── api/                    # Django app
│   │   ├── migrations/         # Database migrations
│   │   ├── models.py          # Professional model
│   │   ├── views.py           # API views
│   │   └── urls.py            # API routes
│   ├── config/                # Django settings
│   ├── db.sqlite3             # SQLite database
│   ├── manage.py              # Django management script
│   └── requirements.txt       # Python dependencies
│
└── frontend/
    ├── app/
    │   ├── components/        # React components
    │   ├── routes/            # Route components
    │   │   └── professionals/ # Professionals pages
    │   ├── app.css           # Global styles
    │   └── root.tsx          # Root layout
    ├── public/               # Static assets
    ├── package.json          # Node dependencies
    └── vite.config.ts        # Vite configuration
```


## Development Notes

- The backend runs on port 8000 by default
- The frontend runs on port 5173 by default
- CORS is configured to allow requests from localhost:5173
- Sample data is automatically created when running migrations

## Assumptions and Trade-offs
- Due to a strict time schedule sticking to around 3 hours, several tradeoffs are made and would definitely need to be addressed to take this from prototype to production.  I will detail the assumptions, tradeoffs, and issues for the frontend and the backend individually.
 
  ### Frontend Summary
    - Implemented using Vite + React Router v7 (for routing/actions), TanStack Table (for data display/filtering), and Tailwind CSS. Main tradeoffs due to time constraints: (1) form validation is incomplete and doesn't show clear error messages, (2) accessibility features (ARIA labels, keyboard navigation, color contrast) need implementation, (3) requirements around required fields were ambiguous and should be clarified, and (4) heavy AI usage for scaffolding requires thorough security audit before production deployment.



  ### Frontend Details
  - The requirements for the technology used for the frontend was limited to just being React.  I went forward with using Vite + React Router to build the foundations of the project to allow for quick and easy routing setup.  This made it trivial to make a page for listing professionals and adding professionals.  It also allows for breaking out the business logic of loading/submitting the pages into React Router loaders and actions.
  - I should've asked for more clarification on the requirements docs on what fields were required.  The requirements seem conflicted on whether or not phone and email were both required.  I assumed name, email OR phone, and source (with the source being a valid source) required and reinforced on the API.  However, the form requires ALL fields to be filled before submitting.
  - Due to time, I felt like I had to lean hard into the AI to get the scaffolding in.  If I had more time, I would be taking more time to more deeply analyze the initial setup and refer to the framework docs to ensure I'm not missing any crucial or critical steps that may cause vulnerabilities in prod down the road.  The tradeoff is that with using AI in a quick capacity like this, you can make yourself vulnerable to security attack vectors.    
  - I leverage React Router's Form framework instead of relying on the native HTML form because it integrates better with React Router's routing and action system.  It makes getting the form data and providing the action result to act off of easier.  The tradeoff here is that it is "magic"- it is not as straightforward as seeing a callback executing when you submit.
  - I pulled in TanStack Table to quickly spin up a table that would be easy to use and easy to work with.  I'm more familiar with it and it helps tremendously with filtering and adding pagination.  The AI did a surprisingly good job implementing it effectively.  TanStack Table is also highly downloaded and regarded and works well as a prebuilt table framework.  It would make extending new filtering and searching features on the data trivial.  The tradeoff is that it does require an additional dependency to utilize but it seems well worth it for the capabilities it can bring.
  - I added pagination to the table for fun to show what TanStack Table can do.  I also added an "Add +" button on that page to add a new professional.  I also included a way to get back with a "View All" button on the "Add New Professional" page.  
  - For improvements or what I'd do to make this better:
    -  I would make sure that the tech stack used is in alignment with company practices.  Do we have any prebuilt components and styling libraries I could leverage to save time and make my app look visually aligned with other NewtonX products?
    - I would want to make sure I get a UI design for this before I implement- I implemented based on the requirements but a rough mockup of the design would be preferred to ensure the design meets product requirements.
    - I would see if there is a desire to have more advanced pagination such as server pagination and more advanced filtering.  It could have a lot of data and making it smarter and more efficient would be top of mind if there is expected to be thousands of professionals.
   - For the "Add New Professional" form, I would add much more robust and clear validation.  It will stop you from submitting but it won't display why- it broke during implementation and I didn't get a chance to go back and fix it.  I would also want to implement standard form components that would take care of a lot of the nuanced details such as highlighting the boxes in red if the form field is incomplete or incorrect on blur. I would also like some way to specify to the user and clarify visually what fields are required like with a red asterisk.
    - It is not likely that this meets accessibility needs- for example, having ARIA labels on buttons and key components (this helps with screen readers a lot), color contrasting standards for those who have color blindness, and keyboard navigation through the form.


  ### Backend Summary
  - Built with Python + Django REST Framework and SQLite for local storage. Used pip + requirements.txt for dependency management (Poetry would be better for production). Main tradeoffs due to time constraints: (1) all logic is in single views file rather than separated into views/serializers/services, (2) SQLite instead of PostgreSQL or external database, (3) no environment-based configuration for different deployment stages, (4) authentication and security hardening not implemented, (5) bulk endpoint error handling could be more robust and descriptive, and (6) requirements clarification needed on which fields are truly required.

  ### Backend Details
  - Went with Python + Django as required by the requirements.  It was recommended to add a couple dependencies to help with making REST APIs in Django and prevent CORS issues.  Full disclosure is that this is my first time making a Python backend application and it was very enjoyable.  I have learned a lot about Python I did not realize.
  - AI did some heavy lifting here but I did do some studying and Python practice prior to increase my velocity in making this project.  
  - I assumed that, based on the instructions, that this was going to be REST API as opposed to something like GRPC.
  - This project does not use a formal dependency management system such as Poetry.  I did try that on the first attempt and it caused me a lot of issues.  Once I figured it out, I could see how it is great and would be a good improvement from what this project uses which is pip + requirements.txt to manage dependencies.  The tradeoff is that pip is very easy to get started and use and requires no additional libraries with it being built into Python.  But requirements management I think would become far more difficult once the project were to grow to have a significant amount of dependencies. 
  - I utilized the sqlite3 database to store the data.  The database is managed in a file stored locally.  This was the fastest and easiest way for it to work for me.
  - The /api/professionals/bulk was the most complex API to implement to ensure that the email or the phone was used as the key to determine if a user already existed and to properly reject the request if an email or phone already existed.  If I had more time, I would see if I could make the error handling more robust and to better convey that to the client.  Right now I think it is limited and doesn't convey as accurately as I would like.
  - For improvements or what I'd do to make this better:
    - Use a formal dependency management system like Poetry.
    - Break out the `professionals` endpoint into new sets of views, serializers, models, and services.  This is far more clean and maintainable once you start expanding the API and have new business requirements and keeps each of the responsibility of these parts separate and distinct.
    - Would need to have setup to connect to an external database, such as a postgreSQL setup locally in a docker container or setup remotely.
    - Have an env set up to be able to change the settings of the database and secrets depending on the environment the database is in (staging, qa, prod, local, etc)
    - Would need to have hardening done to ensure that only proper users can authenticate to use this API and to ensure that security practices (such as safe serialization of data and limiting request sizes) were in place.
    - Clarify the requirements on the POST /api/professionals and bulk API.  Clarifying what fields are required at a minumum on both would've been helpful for implementation.  This was a question I should've asked but didn't realize until later.
    - I would consider changing how the backend handle the strings that the client would receive.  Doing it with codes (like an enum value) allow for more flexibility and reusability.  It puts the responsibility of translation to the client (in English or other languages) and provides better manipulation of the copy so the client can display what they wish in the case of that error.


  ## Extensions
  - How would the system process and interpret the content of the uploaded PDF?
    - I think it would depend on how we want to do it.  Are we wanting to simply store the resume and associate that with a professional or are we wanting to parse the resume to create a professional?  Or both?
      - If we want to store it to be referenced later, we would need to have a way to store it long term like in an AWS S3 bucket.  We could store in the professionals table an id for the resume upload (or for files the user has uploaded) to connect them together.  Or maybe accessing it from the S3 bucket we can tie it to the id on the professional table.
      - If we want to parse it for information, we'd need a 3rd party tool that uses ML to parse and pull out the information for us to then utilize.  We could use it to create a professional or use the data for another purpose.  
  - What is the proposed method for handling the actual file upload?
    - On the frontend we would need to encode the request as a multipart/form-data type.  With React Router set with server side rendering, we would upload it to the Node.js server.  From there, we can decide how we want to send it to the Python backend.  Do we want to encode it as a string and send it along?  Do we want to send a multipart request to the Python backend?  
    - We would want to make sure we set file size limitations and reject requests that are too large to prevent attacks or bogging down server memory resources.
  - What additional functionalities or elements would be incorporated into the frontend for this feature?
    - Depending on what we want to do, we could do a few things:
      - If we are wanting their resume as part of the "Add New Professional" page, we could have an additional form input added to the page to add the resume.  When they submit with the form filled out, it would upload it and create the new professional.  It would show any errors with uploading if it occurs and relevant actions to take based on the issue.
      - We could have a workflow for adding a new professional that would first ask for a resume on the frontend.  We would then take in the resume, parse it, and on success, move them to the next page.  But the next page is the form that will be autofilled with the details from the resume (their name, email, phone, job title, etc).  They could then confirm the information is correct before proceeding.  So it can be a way to alleviate workflow friction.
      - Or we could have a combination of both. We have the single form page with the upload resume option. When you upload, it attempts to parse and autofills the form as well.  It'll all just be on one page.
