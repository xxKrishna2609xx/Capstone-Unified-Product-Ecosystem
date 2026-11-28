import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_report(output_path):
    doc = docx.Document()
    
    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
    # Color Palette Constants
    PRIMARY_COLOR = RGBColor(26, 86, 219)     # Deep Blue
    SECONDARY_COLOR = RGBColor(79, 70, 229)  # Indigo
    TEXT_DARK = RGBColor(15, 23, 42)         # Slate 900
    TEXT_MUTED = RGBColor(100, 116, 139)     # Slate 500
    ACCENT_GREEN = RGBColor(16, 185, 129)    # Emerald Green

    # Document Header / University Title
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_uni = p_uni.add_run("GLA UNIVERSITY, MATHURA")
    run_uni.font.name = "Arial"
    run_uni.font.size = Pt(14)
    run_uni.font.bold = True
    run_uni.font.color.rgb = PRIMARY_COLOR
    
    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_dept = p_dept.add_run("Department of Computer Engineering & Applications\nB.Tech (CSE) – 5th Semester | Batch 6 | Section 3AG\nCourse: Mini Project / Capstone Project")
    run_dept.font.name = "Arial"
    run_dept.font.size = Pt(10)
    run_dept.font.color.rgb = TEXT_MUTED
    
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(4)
    run_title = p_title.add_run("Capstone: Unified Product Experience Ecosystem")
    run_title.font.name = "Arial"
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = PRIMARY_COLOR
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(20)
    run_sub = p_sub.add_run("Comprehensive Technical Architecture, Module Documentation & Equal Task Allocation Report")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(11)
    run_sub.font.italic = True
    run_sub.font.color.rgb = SECONDARY_COLOR

    # Metadata Card Table
    meta_table = doc.add_table(rows=3, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        [("Project Title:", "Capstone: Unified Product Experience Ecosystem"), ("Faculty Guide:", "Mr. Satyam Kumar Jha")],
        [("Academic Batch / Section:", "Batch 6 | Section 3AG (5th Sem)",), ("Institution:", "GLA University, Mathura")],
        [("Technology Stack:", "HTML5, CSS3 (Design Tokens), JavaScript (LocalStorage Reactive Layer)",), ("Currency & Localization:", "INR (₹) | Indian User Personas")]
    ]
    for row_idx, row in enumerate(meta_table.rows):
        for col_idx, cell in enumerate(row.cells):
            label, val = meta_data[row_idx][col_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            r_label = p.add_run(f"{label} ")
            r_label.bold = True
            r_label.font.size = Pt(9.5)
            r_label.font.name = "Arial"
            r_label.font.color.rgb = TEXT_DARK
            r_val = p.add_run(val)
            r_val.font.size = Pt(9.5)
            r_val.font.name = "Arial"
            r_val.font.color.rgb = TEXT_MUTED
            set_cell_background(cell, "F8FAFC")
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 1: Executive Summary & Project Description
    h1 = doc.add_heading("1. Executive Summary & Project Description", level=1)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(6)
    
    p_desc1 = doc.add_paragraph()
    p_desc1.paragraph_format.line_spacing = 1.15
    p_desc1.paragraph_format.space_after = Pt(8)
    p_desc1.add_run(
        "Modern digital products rarely exist as isolated single-purpose pages. Instead, they are composed of multiple distinct user experiences—including a consumer-facing product catalog, a personalized customer account dashboard, and a back-office administrative inventory console. In traditional web development without a complex server backend, building these experiences independently leads to duplicated presentation logic, inconsistent user styling, and divergent data states."
    )

    p_desc2 = doc.add_paragraph()
    p_desc2.paragraph_format.line_spacing = 1.15
    p_desc2.paragraph_format.space_after = Pt(12)
    p_desc2.add_run(
        "The Unified Product Experience Ecosystem addresses this fundamental challenge by creating a cohesive, multi-role web platform constructed entirely with semantic HTML5, modern CSS3 design tokens, and a reactive in-browser JavaScript state layer (store.js). All three major sections—Catalog browsing, Customer Dashboard, and Admin Console—are independently routed yet bound to a synchronized client-side storage engine. Modifications performed in the Admin Console (such as updating stock counts or creating new products) propagate instantaneously across open Catalog and Dashboard tabs using event dispatchers and window storage listeners, completely removing the dependency on an external backend server."
    )

    # Section 2: Objectives & Key Technical Capabilities
    h2 = doc.add_heading("2. Core Objectives & Technical Capabilities", level=1)
    h2.paragraph_format.space_before = Pt(16)
    h2.paragraph_format.space_after = Pt(6)

    objectives = [
        ("Catalog Module with Faceted Filtering: ", "Complete hardware catalog with real-time keyword search, category radio selectors, dynamic price slider in INR (₹1,000 to ₹1,00,000), stock-level badges, and multi-criteria sorting."),
        ("Dynamic Parameterized Product Detail View: ", "URL query-parameter driven inspector (?id=...) providing high-resolution media galleries, detailed technical specifications tables, quantity steppers with inventory caps, and verified Indian customer reviews."),
        ("Personalized Customer Dashboard: ", "Self-service customer portal for Aarav Sharma featuring live VIP badge, bookmarked wishlist manager, editable profile modal dialog, and chronological order history timeline with fulfillment chips."),
        ("Administrative Operations Console: ", "Back-office inventory control room equipped with real-time business gross revenue in INR (₹), full CRUD (Create, Read, Update, Delete) modals, low-stock warnings, JSON backup export, and factory reset utilities."),
        ("Reactive In-Browser State Layer (store.js): ", "Centralized LocalStorage persistence engine utilizing custom pub/sub events (ecosystem:state-change) and native window storage events to maintain real-time cross-module and cross-tab data parity without page refreshes."),
        ("Unified Design System & Theming (ui-components.js): ", "Modular CSS variable tokens for colors, typography, glassmorphism cards, and buttons, coupled with a persistent Dark/Light theme toggler and animated floating toast notifications.")
    ]
    for title, desc in objectives:
        p_obj = doc.add_paragraph(style='List Bullet')
        p_obj.paragraph_format.space_after = Pt(4)
        p_obj.paragraph_format.line_spacing = 1.15
        r_t = p_obj.add_run(title)
        r_t.bold = True
        r_t.font.name = "Arial"
        r_t.font.color.rgb = PRIMARY_COLOR
        r_d = p_obj.add_run(desc)
        r_d.font.name = "Arial"

    # Section 3: Equal Task Allocation (5 Members - 20% Each)
    h3 = doc.add_heading("3. Equal Team Member Task Allocation (20% Equal Contribution)", level=1)
    h3.paragraph_format.space_before = Pt(18)
    h3.paragraph_format.space_after = Pt(8)

    p_alloc_intro = doc.add_paragraph()
    p_alloc_intro.paragraph_format.line_spacing = 1.15
    p_alloc_intro.paragraph_format.space_after = Pt(8)
    p_alloc_intro.add_run(
        "To ensure fair, rigorous, and balanced academic collaboration, the project responsibilities have been divided equally among all 5 students (20% contribution each). Each team member has taken full end-to-end ownership of one distinct HTML application module paired with a dedicated sub-system of the JavaScript reactive state and UI component layer:"
    )

    # Equal Allocation Summary Table
    alloc_table = doc.add_table(rows=6, cols=5)
    alloc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["S.No.", "Student Name & Roll No.", "Assigned Page & Role", "Core Responsibilities & Technical Ownership", "Contribution"]
    hdr_widths = [Inches(0.6), Inches(1.5), Inches(1.4), Inches(2.5), Inches(0.8)]
    
    for i, title in enumerate(headers):
        cell = alloc_table.rows[0].cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(title)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.name = "Arial"
        r.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=140, bottom=140, left=100, right=100)

    team_data = [
        ("1", "Krishna Goyal\n(2415000837)", "index.html\n(Team Lead & Portal Architect)", 
         "• Portal Gateway layout & Architecture Flow Visualizer\n• Core Reactive Store Architecture in js/store.js\n• LocalStorage schema & Pub/Sub event dispatcher\n• System Metrics Engine (Store.getMetrics())\n• Cross-tab storage synchronization listener", "20%\n(Equal Share)"),
        
        ("2", "Kunal Goyal\n(2415000867)", "catalog.html\n(Catalog Discovery & Search Engineer)", 
         "• Catalog shopping floor & 260px sticky sidebar\n• Client-Side Search Engine (name, category, specs)\n• Faceted radio filtering & Price Range slider in INR\n• Multi-criteria sorting logic (price, rating, stock)\n• Stock availability badge logic & quick-buy actions", "20%\n(Equal Share)"),
        
        ("3", "Krati Verma\n(2415000828)", "product-detail.html\n(Product Detail & Order Flow Lead)", 
         "• Dynamic URL query-parameter routing (?id=...)\n• High-resolution media gallery & breadcrumb navigation\n• Technical specifications table generation\n• Stock-bounded quantity stepper adjuster (- / +)\n• 1-Click order execution & inventory deduction engine", "20%\n(Equal Share)"),
        
        ("4", "Kuldeep Pal\n(2415000862)", "dashboard.html\n(Customer Dashboard & State Engineer)", 
         "• User Profile card for Aarav Sharma & Indian address\n• Interactive Profile Settings modal & saveProfile() logic\n• Saved Wishlist manager with direct Buy/Remove actions\n• Chronological Order History timeline with status chips\n• Lifetime spend aggregator in INR (Store.getOrders())", "20%\n(Equal Share)"),
        
        ("5", "Krishna Kumar Tiwari\n(2415000843)", "admin.html\n(Admin Console & Operations Lead)", 
         "• Admin Operations console & red role badge indicator\n• Real-time business revenue & inventory KPI cards\n• Full inventory CRUD engine (Add, Edit, Delete)\n• UI Components Engine in js/ui-components.js\n• Dark/Light theme switcher & Toast notification system", "20%\n(Equal Share)")
    ]

    for row_idx, data in enumerate(team_data, start=1):
        row = alloc_table.rows[row_idx]
        bg_color = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if col_idx in [0, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.font.size = Pt(8.5)
            r.font.name = "Arial"
            if col_idx == 1:
                r.bold = True
                r.font.color.rgb = PRIMARY_COLOR
            elif col_idx == 4:
                r.bold = True
                r.font.color.rgb = ACCENT_GREEN
            else:
                r.font.color.rgb = TEXT_DARK
            set_cell_background(cell, bg_color)
            set_cell_margins(cell, top=100, bottom=100, left=100, right=100)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 4: Detailed Individual Teammate Breakdown & Viva Guide
    h4 = doc.add_heading("4. Comprehensive Teammate Breakdown & Oral Examination (Viva) Guide", level=1)
    h4.paragraph_format.space_before = Pt(16)
    h4.paragraph_format.space_after = Pt(8)

    members_detail = [
        {
            "member": "Teammate 1: Krishna Goyal (Roll No: 2415000837)",
            "role": "Team Lead & Portal Ecosystem Architect",
            "page": "index.html (Ecosystem Portal & Landing Hub)",
            "js_module": "Core State Engine & Reactive Pub/Sub in js/store.js",
            "html_css": [
                "Sticky Header (.site-header): Houses the ⚡ Unified Ecosystem brand logo, cross-module navigation tabs, and active session badge (Role: Portal Gateway).",
                "Hero Banner (.hero): Gradient typography highlighting the multi-role frontend architecture with primary call-to-actions linking directly to Catalog, Dashboard, and Admin.",
                "Ecosystem Pulse Grid (.metrics-grid): Displays 4 dynamic metric cards tracking active catalog devices, gross sales in INR (₹), simulated orders placed, and saved wishlist count.",
                "Architecture Flow Visualizer (.architecture-container): 3 modular nodes plus a center hub illustrating how Catalog, Dashboard, and Admin communicate via browser storage.",
                "Featured Device Grid (.product-card): Top-rated hardware cards with live stock availability chips and direct 'Inspect Specs' routing."
            ],
            "js_code": [
                "Store Initialization & Storage Schema: Architected the central Store object, STORAGE_KEYS mappings, and fallback error handling for corrupted localStorage states.",
                "Event Dispatcher (Store.emit()): Developed the custom event engine triggering 'ecosystem:state-change' on every state mutation.",
                "Cross-Tab Synchronization: Bound window.addEventListener('storage', ...) so external browser tabs instantly mirror inventory changes without full page reloads.",
                "Analytics Metrics Engine (Store.getMetrics()): Computes total products, aggregate stock units, gross revenue in INR, and low-stock count (stock <= 5)."
            ],
            "viva": "My responsibility was to establish the central portal and architect the client-side reactive store. I built index.html to visually communicate the ecosystem architecture to users, and developed the Pub/Sub event dispatcher and cross-tab storage synchronizer in store.js that allows all 5 pages to react dynamically to state mutations without any server backend."
        },
        {
            "member": "Teammate 2: Kunal Goyal (Roll No: 2415000867)",
            "role": "Catalog Discovery & Faceted Search Engineer",
            "page": "catalog.html (Product Catalog Module)",
            "js_module": "Client-Side Search, Faceted Filter Engine & Sorting in catalog.html",
            "html_css": [
                "Two-Column Split Layout (.catalog-layout): Responsive 260px sticky sidebar paired with a 3-column responsive product card grid.",
                "Faceted Filter Controls (.filter-sidebar): Keyword search bar, category radio options (Audio, Wearables, Electronics, Accessories), price range slider, and In-Stock checkbox.",
                "Results & Sorting Bar (.card): Live counter ('Showing X of Y items') and sort selector dropdown for price, ratings, and stock levels.",
                "Dynamic Product Card Grid: Product cards featuring hover zoom, wishlist heart toggle (❤️/🤍), INR price tags (₹5,999–₹49,999), and live stock badges.",
                "Empty Search State (.card): Graceful fallback illustration and 'Reset All Filters' button displayed when search criteria yield zero matches."
            ],
            "js_code": [
                "Multi-Attribute Filter Function (renderCatalog()): Evaluates keyword matches against product names, categories, and technical descriptions simultaneously.",
                "Dynamic Range Slider: Binds the range input to update price filters up to ₹1,00,000 with real-time numeric formatted text display in INR.",
                "Multi-Criteria Sorting Algorithms: Implements dynamic array sorting for price-asc, price-desc, highest rating, and available inventory stock.",
                "Instant Wishlist & Order Trigger: Directly interfaces with Store.toggleWishlist() and quickBuyProduct() with real-time DOM badge toggling."
            ],
            "viva": "I owned the consumer discovery experience in catalog.html. I engineered the faceted client-side filtering engine that performs multi-criteria filtering across categories, keyword strings, price ranges in INR, and inventory availability, alongside dynamic sorting algorithms that operate entirely in memory."
        },
        {
            "member": "Teammate 3: Krati Verma (Roll No: 2415000828)",
            "role": "Product Detail & Order Flow Engineer",
            "page": "product-detail.html (Detailed Product Inspection View)",
            "js_module": "Parameterized URL Routing, Technical Specs Table & Instant Checkout Flow",
            "html_css": [
                "Hierarchical Breadcrumb Trail (<nav>): Path indicator ('Portal > Catalog > Product Name') allowing shoppers to retain structural context.",
                "Gallery & Metadata Layout (.product-detail-grid): Split view with high-res product visual on the left and technical specifications, SKU, and ratings on the right.",
                "Technical Specifications Table (.specs-table): Semantic table displaying custom parameters such as Battery Life, Connectivity, Driver Size, Weight, and Official Warranty.",
                "Purchasing Action Card (.card): Stepper quantity selector (- / +), subtotal calculator display in INR (₹), 'Complete Instant Order' CTA, and Wishlist bookmark button.",
                "Verified Customer Reviews Section: Trust verification cards featuring 5-star ratings and authentic feedback from Indian customer profiles (Rohan Verma and Priya Iyer)."
            ],
            "js_code": [
                "Parameterized URL Query Loader: Extracts ?id=... from window.location.search and queries Store.getProductById() with graceful fallback to catalog seed data.",
                "Dynamic Specs Generation: Programmatically parses the product's specs dictionary into structured table rows.",
                "Inventory-Bounded Stepper: Bounds quantity selection strictly between 1 and product.stock, preventing checkout beyond available inventory.",
                "Order Placement & Stock Deduction: Triggers Store.createOrder(), automatically generating unique order IDs (ORD-XXXX), deducting warehouse stock, and writing to customer history."
            ],
            "viva": "My primary focus was product inspection and transaction fulfillment in product-detail.html. I developed the dynamic query parameter parser that extracts product IDs from the URL, built the technical specifications table renderer, and created the purchasing flow that bounds quantity selection to live inventory and deducts warehouse stock in real time."
        },
        {
            "member": "Teammate 4: Kuldeep Pal (Roll No: 2415000862)",
            "role": "Customer Dashboard & State Integration Engineer",
            "page": "dashboard.html (Customer Account & Order Tracking Hub)",
            "js_module": "Customer Profile Management, Wishlist Manager & Order History Timeline",
            "html_css": [
                "Customer Profile Card (.user-profile-card): Circular avatar, verified VIP Customer badge, Indian customer identity for Aarav Sharma, email, and Bengaluru shipping address.",
                "Account KPI Summary: Real-time statistic chips showing total orders placed, saved wishlist count, and aggregate lifetime spend in INR (₹).",
                "Saved Wishlist Grid (.grid-cols-2): Horizontal device cards with product imagery, pricing, 'View Specs' routing, and quick 'Buy' or 'Remove' controls.",
                "Order History Timeline (.order-timeline-item): Chronological order ledger featuring unique order IDs, formatted transaction dates, itemized receipts, and colored status chips.",
                "Profile Settings Modal Form (#profile-modal): Accessible modal form with fields for Name, Email, Address, and Avatar URL."
            ],
            "js_code": [
                "Profile State Management: Implements Store.getProfile() and Store.saveProfile() with immediate DOM updating upon modal form submission.",
                "Wishlist Aggregator: Filters the global product catalog against the active customer's wishlist IDs, dynamically rendering interactive cards with remove handlers.",
                "Order Tracking Timeline Engine: Renders stored order records sorted chronologically, calculating item subtotals, formatting Indian dates, and mapping delivery status chips.",
                "Cross-Section Synchronization: Subscribes to Store.subscribe() to automatically update order history whenever purchases are initiated from Catalog or Detail pages."
            ],
            "viva": "I developed the post-purchase customer hub in dashboard.html. I implemented the user profile management engine with an interactive settings modal, built the bookmarked wishlist manager, and developed the chronological order fulfillment timeline that tracks simulated transactions in real time."
        },
        {
            "member": "Teammate 5: Krishna Kumar Tiwari (Roll No: 2415000843)",
            "role": "Admin Console & Operations Engineer",
            "page": "admin.html (Administrative Operations & Analytics Console)",
            "js_module": "Full Inventory CRUD Engine, Modal Form Controllers & UI Component System",
            "html_css": [
                "Administrative Header & Role Badge: Distinct red indicator dot designating System Administrator privileges.",
                "Operations KPI Grid (.metrics-grid): Executive summary cards calculating simulated gross revenue in INR (₹), active catalog count, total warehouse inventory units, and low-stock alerts.",
                "Comprehensive Inventory Table (.admin-table): Data-dense tabular view showing thumbnails, SKU identifiers, product categories, prices in INR, and color-coded stock alerts.",
                "Row Action Group: Direct access buttons for inspect (👁️), modal editing (✏️), and permanent deletion (🗑️).",
                "Add Product Modal & System Status Card: Dialog with two-column form controls for publishing new items, complemented by backup and factory reset options."
            ],
            "js_code": [
                "Full Product CRUD Implementation: Authored Store.addProduct(), Store.updateProduct(), and Store.deleteProduct() with instant data validation.",
                "Add & Edit Modal Form Controllers: Handles modal state, pre-populating existing product details during editing and resetting forms on creation.",
                "Theme Engine (ui-components.js): Engineered the global Light/Dark mode switcher (🌙 / ☀️) persisting across all 5 pages via localStorage.",
                "Toast Notification System (showToast()): Built the animated floating alert system informing users of successful orders, updates, and removals.",
                "Data Export & Factory Reset Utilities: Implemented client-side JSON file generation for inventory backups and complete factory reset restoration."
            ],
            "viva": "My responsibility was to lead administrative operations and design the global UI component engine. I developed admin.html with full inventory CRUD capabilities, built the executive KPI analytics calculations, and engineered the shared Theme Switcher and Toast Notification engines in ui-components.js."
        }
    ]

    for member in members_detail:
        h_m = doc.add_heading(member["member"], level=2)
        h_m.paragraph_format.space_before = Pt(14)
        h_m.paragraph_format.space_after = Pt(4)

        p_subm = doc.add_paragraph()
        p_subm.paragraph_format.space_after = Pt(6)
        r_role = p_subm.add_run(f"Project Role: {member['role']}  |  Equal Contribution: 20%\n")
        r_role.bold = True
        r_role.font.color.rgb = SECONDARY_COLOR
        r_role.font.size = Pt(9.5)
        r_page = p_subm.add_run(f"Assigned HTML Page: {member['page']}\n")
        r_page.font.size = Pt(9.5)
        r_js = p_subm.add_run(f"Assigned JavaScript / State Subsystem: {member['js_module']}")
        r_js.font.size = Pt(9.5)
        r_js.bold = True

        # Frontend Responsibilities
        p_fe_hdr = doc.add_paragraph()
        p_fe_hdr.paragraph_format.space_before = Pt(6)
        p_fe_hdr.paragraph_format.space_after = Pt(2)
        r_fe = p_fe_hdr.add_run("A. Frontend & Layout Responsibilities:")
        r_fe.bold = True
        r_fe.font.color.rgb = PRIMARY_COLOR
        r_fe.font.size = Pt(9.5)

        for item in member["html_css"]:
            p_item = doc.add_paragraph(style='List Bullet')
            p_item.paragraph_format.space_after = Pt(2)
            p_item.paragraph_format.line_spacing = 1.15
            p_item.add_run(item).font.size = Pt(9)

        # JS Responsibilities
        p_js_hdr = doc.add_paragraph()
        p_js_hdr.paragraph_format.space_before = Pt(6)
        p_js_hdr.paragraph_format.space_after = Pt(2)
        r_jsh = p_js_hdr.add_run("B. JavaScript Logic & Data Layer Ownership:")
        r_jsh.bold = True
        r_jsh.font.color.rgb = PRIMARY_COLOR
        r_jsh.font.size = Pt(9.5)

        for item in member["js_code"]:
            p_item = doc.add_paragraph(style='List Bullet')
            p_item.paragraph_format.space_after = Pt(2)
            p_item.paragraph_format.line_spacing = 1.15
            p_item.add_run(item).font.size = Pt(9)

        # Viva Pitch Box
        p_viva = doc.add_paragraph()
        p_viva.paragraph_format.space_before = Pt(6)
        p_viva.paragraph_format.space_after = Pt(10)
        p_viva.paragraph_format.line_spacing = 1.15
        r_vh = p_viva.add_run("Oral Viva Presentation Pitch: ")
        r_vh.bold = True
        r_vh.font.color.rgb = TEXT_DARK
        r_vh.font.size = Pt(9)
        r_vt = p_viva.add_run(f'"{member["viva"]}"')
        r_vt.italic = True
        r_vt.font.size = Pt(9)
        r_vt.font.color.rgb = TEXT_MUTED

    # Section 5: Technical Architecture & Shared Infrastructure
    h5 = doc.add_heading("5. Shared Technical Infrastructure & Directory Architecture", level=1)
    h5.paragraph_format.space_before = Pt(16)
    h5.paragraph_format.space_after = Pt(6)

    p_arch = doc.add_paragraph()
    p_arch.paragraph_format.line_spacing = 1.15
    p_arch.paragraph_format.space_after = Pt(8)
    p_arch.add_run(
        "The entire ecosystem is organized into a clean, modular file directory where presentation markup, styling tokens, and reactive data logic are cleanly separated across dedicated modules:"
    )

    p_tree = doc.add_paragraph()
    p_tree.paragraph_format.line_spacing = 1.1
    p_tree.paragraph_format.space_after = Pt(12)
    tree_text = (
        "Mini-Project 2/\n"
        "├── index.html            # [Page 1] Portal Gateway & Ecosystem Overview\n"
        "├── catalog.html          # [Page 2] Product Catalog (Search, Filter, Sort, Buy)\n"
        "├── product-detail.html   # [Page 3] In-Depth Product Specs & Order Flow\n"
        "├── dashboard.html        # [Page 4] User Profile, Wishlist & Order History\n"
        "├── admin.html            # [Page 5] Admin Inventory Management & Analytics\n"
        "│\n"
        "├── css/\n"
        "│   ├── design-system.css # Shared CSS design tokens, color variables, buttons, badges\n"
        "│   ├── navbar.css        # Responsive navigation bar, role indicators, mobile drawer\n"
        "│   └── pages.css         # Page-specific styling for grids, tables, and visualizer\n"
        "│\n"
        "├── js/\n"
        "│   ├── store.js          # Shared reactive in-browser data layer (LocalStorage & Events)\n"
        "│   └── ui-components.js  # Theme toggler, toasts, modal controllers & navbar sync\n"
        "│\n"
        "└── README.md             # Project documentation & execution guide"
    )
    r_tr = p_tree.add_run(tree_text)
    r_tr.font.name = "Consolas"
    r_tr.font.size = Pt(8.5)
    r_tr.font.color.rgb = PRIMARY_COLOR

    # Section 6: Tools & Technologies Table
    h6 = doc.add_heading("6. Tools, Technologies & Evaluation Readiness", level=1)
    h6.paragraph_format.space_before = Pt(16)
    h6.paragraph_format.space_after = Pt(6)

    tools_data = [
        ("Markup & Semantics", "HTML5 (Semantic tags: <header>, <main>, <aside>, <section>, <nav>, <footer>)"),
        ("Styling & Responsive Layout", "CSS3 (CSS Custom Variables, Flexbox, CSS Grid, Glassmorphism, Light/Dark Modes)"),
        ("State Management & Logic", "Modern JavaScript ES6+ (LocalStorage Persistence, CustomEvent Pub/Sub, Storage Event API)"),
        ("Version Control & Branching", "Git & GitHub (dev feature branch merged seamlessly into main)"),
        ("Editor & Environment", "Visual Studio Code, PowerShell, Live Server / Python HTTP Server"),
        ("Academic Institution", "GLA University, Department of Computer Engineering & Applications")
    ]
    t_tools = doc.add_table(rows=7, cols=2)
    t_tools.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_tools.rows[0].cells[0].text = "Category"
    t_tools.rows[0].cells[1].text = "Technology / Tool Utilized"
    for c in t_tools.rows[0].cells:
        c.paragraphs[0].runs[0].font.bold = True
        c.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=120, bottom=120, left=100, right=100)

    for idx, (cat, val) in enumerate(tools_data, start=1):
        r = t_tools.rows[idx]
        r.cells[0].text = cat
        r.cells[1].text = val
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        for c in r.cells:
            c.paragraphs[0].runs[0].font.size = Pt(8.5)
            c.paragraphs[0].runs[0].font.name = "Arial"
            set_cell_background(c, bg)
            set_cell_margins(c, top=90, bottom=90, left=100, right=100)

    # Signatures
    doc.add_paragraph().paragraph_format.space_after = Pt(30)
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_sig = p_sig.add_run("_______________________________\nSignature of Faculty Mentor / Guide\n(Mr. Satyam Kumar Jha)")
    r_sig.font.name = "Arial"
    r_sig.font.size = Pt(10)
    r_sig.font.bold = True
    r_sig.font.color.rgb = TEXT_DARK

    doc.save(output_path)
    print(f"Successfully created report at {output_path}")

if __name__ == '__main__':
    create_report("Unified_Product_Experience_Ecosystem_Report_Updated.docx")
