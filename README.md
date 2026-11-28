# Unified Product Experience Ecosystem

A modern, cohesive 5-page frontend web application demonstrating advanced client-side state management, multi-role product architecture, responsive design, and real-time cross-module synchronization using a shared in-browser data layer.

> **Active Development Branch**: `dev`

---

## 🚀 Key Highlights & The 5 Pages

1. **`index.html` — Ecosystem Portal & Landing Hub**:
   - Architectural workflow visualizer explaining the relationship between the 3 modules.
   - Live ecosystem KPI pulse counters (Active Products, Gross Sales in ₹, Orders Placed, Wishlist Count).
   - Module navigators for direct access to Customer, User, and Administrator workflows.
   - Dynamic featured product cards with real-time wishlist toggle and quick checkout.

2. **`catalog.html` — Product Catalog Module**:
   - Live search input matching keywords across titles, categories, and descriptions.
   - Category radio selectors (*All Categories, Audio, Wearables, Electronics, Accessories*).
   - Dynamic Price Range slider in INR (₹1,000 to ₹1,00,000) and "In Stock Only" toggle.
   - Multi-option sorting (Featured, Price: Low-to-High, Price: High-to-Low, Rating, Stock).
   - Color-coded availability chips (*In Stock*, *Only 5 left*, *Out of Stock*).
   - Instant "Quick Buy" and Wishlist heart toggles.

3. **`product-detail.html` — In-Depth Product Inspector**:
   - Parameterized query loader (`?id=...`) reading product records from `Store`.
   - Technical specifications table with clean metadata breakdown.
   - Interactive quantity stepper (`-` / `+`) bounded by real-time available stock.
   - Subtotal live calculation in INR (`₹`) and simulated 1-click purchase.
   - Verified Indian customer reviews (**Rohan Verma** & **Priya Iyer**).

4. **`dashboard.html` — User Dashboard Module**:
   - Customer profile card for **Aarav Sharma** with an editable profile modal saved directly to local state.
   - Dynamic Wishlist manager with direct "View Specs", "Buy", and "Remove" actions.
   - Chronological Order History timeline with itemized receipts, delivery status badges (*Delivered*, *In Transit*), and lifetime spend calculation in ₹.

5. **`admin.html` — Admin Operations Console**:
   - Operations KPI cards (Gross Revenue in ₹, Active Items, Total Inventory Units, Low-Stock Warnings).
   - Comprehensive searchable inventory data table with stock level alerts.
   - **Full CRUD Capabilities**:
     - **Add**: Modal to publish new products with images, categories, and initial stock.
     - **Edit**: Modal to update product titles, categories, prices in ₹, and stock counts.
     - **Delete**: Permanent deletion with instant propagation to catalog and wishlist.
   - One-click **JSON Data Export** and **Factory Reset** utilities.

---

## 🔄 Shared In-Browser Data Layer (`js/`)

- **`js/store.js`**:
  - Implements client-side reactive state management via `localStorage`.
  - Dispatches `ecosystem:state-change` events and listens to native `storage` events.
  - **Cross-Tab Synchronization**: Actions performed in `admin.html` (e.g., updating price or deducting stock) automatically update open tabs of `catalog.html` and `dashboard.html` without refreshing.
  - Full seed dataset formatted in **INR (`₹`)** with Indian user personas.
- **`js/ui-components.js`**:
  - Persistent Light & Dark Theme toggler (`🌙 / ☀️`).
  - Animated floating toast notifications for user actions.
  - Accessible modal dialog controller.
  - Header Wishlist badge counter dynamically kept in sync across all pages.

---

## 🎨 Unified Design System (`css/`)

- **`css/design-system.css`**: CSS variables for colors, typography, elevations, buttons, badges, modals, and toasts.
- **`css/navbar.css`**: Sticky navigation header, brand logo, role badges, and mobile drawer.
- **`css/pages.css`**: Page-specific layouts for catalog split grids, specifications tables, dashboard cards, and admin tables.

---

## 📁 Project Structure

```
Mini-Project 2/
├── index.html            # [Page 1] Portal Gateway & Ecosystem Overview
├── catalog.html          # [Page 2] Product Catalog (Search, Filter, Sort, Buy)
├── product-detail.html   # [Page 3] In-Depth Product Specs & Order Flow
├── dashboard.html        # [Page 4] User Profile, Wishlist & Order History
├── admin.html            # [Page 5] Admin Inventory Management & Analytics
│
├── css/
│   ├── design-system.css # Core variables, typography, buttons, badges, cards
│   ├── navbar.css        # Responsive navigation header & role badges
│   └── pages.css         # Page-specific grids, tables, and layouts
│
├── js/
│   ├── store.js          # Shared reactive in-browser data layer (LocalStorage & Events)
│   └── ui-components.js  # Theme toggler, toasts, modal controller & navbar sync
│
└── README.md             # Project documentation
```

---

## 💻 How to Run the Project

1. **Directly in Browser**:
   Open **`index.html`** in any modern web browser (Chrome, Edge, Firefox, Safari).

2. **Using a Local Server**:
   ```bash
   python -m http.server 3000
   ```
   Then open `http://localhost:3000` in your browser.
