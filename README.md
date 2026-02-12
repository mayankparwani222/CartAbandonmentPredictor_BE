This project is a machine learning powered FastAPI backend that predicts the probability of a user abandoning a booking/cart based on session behavior data.

It simulates a real-world e-commerce analytics system where user activity is stored in a database, processed by a trained ML model, and served through a REST API.

Data Flow :-

flowchart LR
DB[(Bookings DB)]
Features[Feature Extraction]
Scale[StandardScaler]
Model[ML Model]
API[FastAPI Response]

DB --> Features --> Scale --> Model --> API