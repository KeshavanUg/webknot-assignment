# Campus Event Management Platform – Design Document

## 1. Data to Track
- **Events**: Details about each event (name, type, date, college, etc.)
- **Students**: Student information (name, email, college, etc.)
- **Registrations**: Which students registered for which events
- **Attendance**: Which students attended which events
- **Feedback**: Ratings (1–5) and optional comments from students for events

## 2. Database Schema (ER Diagram/Table Sketch)

**Tables:**
- `Colleges` (id, name)
- `Students` (id, name, email, college_id)
- `Events` (id, name, type, date, college_id)
- `Registrations` (id, student_id, event_id, registered_at)
- `Attendance` (id, student_id, event_id, attended_at)
- `Feedback` (id, student_id, event_id, rating, comment, submitted_at)

**Relationships:**
- Each event and student is linked to a college
- Registrations, attendance, and feedback link students to events

## 3. API Design

| Endpoint                | Method | Description                        |
|------------------------|--------|------------------------------------|
| /events                | POST   | Create a new event                 |
| /students              | POST   | Register a new student             |
| /register              | POST   | Register a student for an event    |
| /attendance            | POST   | Mark attendance for a student      |
| /feedback              | POST   | Submit feedback for an event       |
| /reports/registrations | GET    | Total registrations per event      |
| /reports/attendance    | GET    | Attendance percentage per event    |
| /reports/feedback      | GET    | Average feedback score per event   |
| /reports/popularity    | GET    | Events sorted by registrations     |
| /reports/participation | GET    | Events attended per student        |
| /reports/top3          | GET    | Top 3 most active students         |
| /reports/filter        | GET    | Filtered reports by event type     |

## 4. Workflows (Sequence)

### Registration
1. Student registers (or is already registered)
2. Student registers for an event

### Attendance
1. On event day, student checks in (attendance marked)

### Feedback
1. After event, student submits feedback (rating 1–5)

### Reporting
1. Admin queries reports (popularity, participation, etc.)

## 5. Assumptions & Edge Cases
- Event IDs are unique across all colleges
- One large dataset for all colleges (college_id used for separation)
- Duplicate registrations are prevented by unique constraints
- Feedback is optional, but only one feedback per student per event
- Events can be cancelled (status field can be added if needed)
- Missing feedback is handled (average calculated only for submitted feedback)

---

**(ER diagram and sequence diagrams can be added as images or drawn using tools like dbdiagram.io, draw.io, or by hand and scanned.)**
