# API documentation

Base URL: http://localhost:5000/api. Except registration/login, send Authorization: Bearer <JWT>. JSON endpoints use Content-Type: application/json; upload uses multipart form data with field video.

Errors return { "message": "..." }. Analysis status values include uploaded, queued, processing, completed, and failed. Event review actions are confirmed, dismissed and uncertain.
