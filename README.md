# Flask SCADA-GIS Integration Project

A sample backend application demonstrating integration between SCADA telemetry systems and ArcGIS Enterprise using Flask REST APIs, PostgreSQL, OAuth2/OIDC authentication, and asynchronous message processing.

## 1. Project Overview

This project demonstrates a SCADA-GIS integration architecture for electric utility network management.

The application is designed to receive SCADA telemetry information, process electrical asset data, and integrate operational information with ArcGIS Enterprise Feature Services.

The backend is developed using Python Flask REST APIs, with PostgreSQL for data persistence and OAuth2/OIDC for secure authentication.

A React-based dashboard is used as the frontend client.

## 2. Project Objectives

- Develop REST APIs using Python Flask.
- Implement OAuth2/OIDC authentication and authorization.
- Integrate PostgreSQL for telemetry, device, and alarm data management.
- Implement secure API access using Bearer tokens.
- Demonstrate SCADA telemetry processing.
- Integrate SCADA operational information with ArcGIS Enterprise Feature Services.
- Design asynchronous processing using RabbitMQ and background workers.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| API | REST API, JSON |
| Authentication | OAuth2, OpenID Connect, PKCE |
| Database | PostgreSQL |
| ORM | Flask-SQLAlchemy |
| Database Migration | Flask-Migrate |
| Message Broker | RabbitMQ (integration stage) |
| Background Processing | Python Worker |
| Frontend | React.js |
| GIS Platform | ArcGIS Enterprise |
| GIS Services | ArcGIS REST API, Feature Services |
| Version Control | Git, GitHub |





Note: RabbitMQ/background-worker integration and the corresponding GIS update workflow are planned integration stages where not yet implemented.

## 4. Major Project Modules

### Module 1: Flask REST API

Developed backend REST APIs using Flask.

Responsibilities:

- Receive SCADA telemetry requests.
- Manage device information.
- Manage telemetry records.
- Handle alarm information.
- Provide REST endpoints for frontend applications.
- Validate incoming API requests.
- Communicate with PostgreSQL.

### Module 2: OAuth2 / OpenID Connect Authentication

Implemented an authentication server using Authlib.

Authentication workflow:

1. React application initiates the authentication request.
2. User is redirected to the Flask authorization endpoint.
3. User authenticates with the application.
4. Authorization code is generated.
5. React client exchanges the authorization code using PKCE.
6. Access token and ID token are issued.
7. React application uses the access token to access protected REST APIs.

Implemented authentication concepts:

- OAuth2 Authorization Code Flow.
- PKCE (Proof Key for Code Exchange).
- OpenID Connect.
- Access tokens.
- Refresh tokens.
- Bearer token authentication.
- Protected API endpoints.

### Module 3: PostgreSQL Database Integration

PostgreSQL is used for application data management.

The database design includes models for:

- Users
- OAuth clients
- Authorization codes
- OAuth tokens
- SCADA devices
- Telemetry records
- Alarm records
- Audit information

Flask-SQLAlchemy is used for database operations, and Flask-Migrate manages database schema migrations.

### Module 4: React Frontend Integration

A React application acts as the SCADA dashboard client.

Responsibilities:

- User authentication.
- OAuth2 authorization code flow with PKCE.
- Access protected Flask REST APIs.
- Display device information.
- Display telemetry information.
- Display alarm information.

### Module 5: RabbitMQ and Background Processing

Planned asynchronous processing architecture:

- Receive telemetry through Flask REST APIs.
- Store telemetry information in PostgreSQL.
- Publish telemetry events to RabbitMQ.
- Process events through background workers.
- Handle retry and failed-message processing.
- Update ArcGIS Feature Services through ArcGIS REST APIs.

## 5. SCADA-GIS Integration Workflow

The intended integration workflow is:

1. SCADA system generates device telemetry.
2. Flask REST API receives telemetry information.
3. Backend validates the incoming request.
4. Telemetry information is stored in PostgreSQL.
5. Message broker distributes events for asynchronous processing.
6. Background worker processes the telemetry event.
7. Worker communicates with ArcGIS Enterprise Feature Services.
8. GIS asset information is updated where applicable.
9. Updated information can be displayed through the React dashboard.

## 6. ArcGIS Enterprise Integration

ArcGIS Enterprise provides the GIS platform for managing electric utility network information.

The integration is designed around:

- ArcGIS Enterprise Portal.
- ArcGIS Server.
- Hosted or referenced Feature Services, depending on deployment.
- Utility Network datasets.
- ArcGIS REST API.
- Feature Service query and edit operations.


## 7. Developer

**Arvind Kumar**

GIS Developer | Python Flask | ArcGIS Enterprise | Utility Network | SCADA-GIS Integration

GitHub: git@github.com:ArvindKumar-GIS/flask-scada-gis-integration.git

---

**Disclaimer:** This is an independently developed sample/portfolio project for demonstrating Flask backend development and SCADA-GIS integration concepts. It does not contain proprietary client data or confidential production code.