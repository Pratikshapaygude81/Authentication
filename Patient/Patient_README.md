# Patient App

## Overview
The Patient app manages patient registration and patient-specific information.

Each patient profile is connected to the CustomUser model in the Authentication app through a OneToOneField relationship.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/patient/patients/` | Registers a new patient with authentication and patient-specific details. |
| GET | `/api/patient/patients/` | Retrieves only the authenticated patient's profile. |
| GET | `/api/patient/patients/{id}/` | Retrieves the authenticated patient's profile using its ID. |
| PUT | `/api/patient/patients/{id}/` | Updates all editable fields of the authenticated patient's profile. |
| PATCH | `/api/patient/patients/{id}/` | Partially updates the authenticated patient's profile. |
| DELETE | `/api/patient/patients/{id}/` | Deletes the authenticated patient's profile. |

## Patient Registration Fields

### Common User Information
- First name
- Last name
- Email
- Phone number
- Password
- Confirm password

### Patient-Specific Information
- Date of birth
- Gender
- Address
- Blood group

## Access Control
- Patients can access only their own profiles.
- Patients cannot retrieve other patients' records.
- Requests for another patient's profile return 404 Not Found.
- Authentication is required for profile retrieval, update, and deletion.

## Database Relationship
- One patient profile belongs to one CustomUser.
- One CustomUser can have one patient profile.

## Technologies
- Django
- Django REST Framework
- PostgreSQL