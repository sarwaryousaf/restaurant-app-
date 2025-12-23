# Restaurant Chatbot MVP Schedule (Nov 28 - Dec 16)

## Phase 1: Foundation & Database (Nov 28 - Dec 1)
- **Nov 28 (Fri)**: Project Setup & Planning.
  - [x] Define requirements, intents, and flows.
  - [x] Create initial file structure.
- **Nov 29 (Sat)**: Database Implementation.
  - [ ] Set up SQL database environment.
  - [ ] Run `schema.sql` to create tables.
  - [ ] Verify data persistence.
- **Nov 30 (Sun)**: API Development (Basic).
  - [ ] Setup FastAPI/Node.js server.
  - [ ] Implement `GET /menu` and `GET /orders`.
- **Dec 01 (Mon)**: API Development (Advanced).
  - [ ] Implement `POST /orders` (Create).
  - [ ] Implement `POST /orders/{id}/cancel`.
  - [ ] Connect API to real Database (replace mocks).

## Phase 2: Chatbot Core (Dec 2 - Dec 6)
- **Dec 02 (Tue)**: Intent Recognition Refinement.
  - [ ] Improve keyword matching or integrate NLP library.
  - [ ] Test against `intents.md` samples.
- **Dec 03 (Wed)**: Core Flows - Menu & FAQ.
  - [ ] Connect Chatbot `show_menu` to API.
  - [ ] Implement `answer_faq` responses.
- **Dec 04 (Thu)**: Core Flows - Ordering.
  - [ ] Implement multi-step order flow (Item -> Qty -> Confirm).
  - [ ] Integrate `create_order` API call.
- **Dec 05 (Fri)**: Core Flows - Tracking & Management.
  - [ ] Implement `track_order` status check via API.
  - [ ] Implement `cancel_order` flow.
- **Dec 06 (Sat)**: Chatbot Testing & Polish.
  - [ ] Handle edge cases (invalid IDs, empty cart).
  - [ ] Refine bot responses/personality.

## Phase 3: Dashboard & Admin (Dec 7 - Dec 11)
- **Dec 07 (Sun)**: Dashboard Setup.
  - [ ] Create HTML/CSS layout based on `dashboard_design.md`.
  - [ ] Setup static asset serving.
- **Dec 08 (Mon)**: Dashboard API Integration.
  - [ ] Connect frontend to `GET /orders` and `GET /menu`.
  - [ ] Display "Key Metrics" cards with real data.
- **Dec 09 (Tue)**: Charts Integration (Part 1).
  - [ ] Implement "Order Status" Pie Chart using `charts.js`.
  - [ ] Fetch live status counts from API.
- **Dec 10 (Wed)**: Charts Integration (Part 2) & Tables.
  - [ ] Implement "Daily Orders" Bar Chart.
  - [ ] Build "Recent Orders" table with "View Details" button.
- **Dec 11 (Thu)**: Menu Management UI.
  - [ ] Create "Menu List" table.
  - [ ] (Optional) Add "Edit/Delete Item" functionality.

## Phase 4: Testing & Launch (Dec 12 - Dec 16)
- **Dec 12 (Fri)**: Integration Testing.
  - [ ] Test full loop: User orders on Bot -> Appears on Dashboard.
  - [ ] Test Admin updates status -> User tracks update.
- **Dec 13 (Sat)**: Buffer / Bug Fixes.
  - [ ] Address any issues found during testing.
- **Dec 14 (Sun)**: UI/UX Polish.
  - [ ] Improve Dashboard CSS/Styling.
  - [ ] Format Chatbot messages (emojis, spacing).
- **Dec 15 (Mon)**: Documentation & Walkthrough.
  - [ ] Finalize `walkthrough.md`.
  - [ ] Record demo video (optional).
- **Dec 16 (Tue)**: MVP Launch.
  - [ ] Final deployment check.
  - [ ] Project Handover.
