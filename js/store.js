/**
 * ==========================================================================
 * UNIFIED PRODUCT EXPERIENCE ECOSYSTEM - SHARED DATA LAYER (store.js)
 * ==========================================================================
 * Handles in-browser state persistence via LocalStorage, cross-tab reactive
 * event synchronization, and full CRUD operations with INR currency.
 */

const STORAGE_KEYS = {
  PRODUCTS: 'eco_products_inr_v1',
  ORDERS: 'eco_orders_inr_v1',
  WISHLIST: 'eco_wishlist_inr_v1',
  PROFILE: 'eco_profile_inr_v1',
  THEME: 'eco_theme_inr_v1'
};

// Default Seed Data with INR pricing
const DEFAULT_PRODUCTS = [
  {
    id: 'prod-101',
    name: 'Aura Wireless Noise-Cancelling Headphones',
    category: 'Audio',
    price: 19999,
    rating: 4.8,
    stock: 18,
    image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700&auto=format&fit=crop&q=80',
    description: 'Immersive sound with 40-hour battery life, hybrid active noise cancellation, and ultra-plush memory foam cushions for all-day comfort.',
    featured: true,
    specs: {
      'Battery Life': '40 Hours (ANC On) / 60 Hours (Standard)',
      'Connectivity': 'Bluetooth 5.3 & 3.5mm Aux',
      'Driver Size': '40mm Custom Titanium Dome',
      'Weight': '250g',
      'Active Noise Cancellation': 'Hybrid ANC with Transparency Mode',
      'Warranty': '2 Years Official Coverage'
    }
  },
  {
    id: 'prod-102',
    name: 'Chronos Smartwatch Series 6',
    category: 'Wearables',
    price: 24999,
    rating: 4.9,
    stock: 12,
    image: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=700&auto=format&fit=crop&q=80',
    description: 'All-day health tracking, edge-to-edge AMOLED display, ECG and SpO2 monitoring, and water resistance up to 50 meters.',
    featured: true,
    specs: {
      'Display': '1.9" AMOLED Always-On',
      'Battery': '7 Days Typical Usage',
      'Water Resistance': '50m (5 ATM)',
      'Sensors': 'Optical Heart, SpO2, Accelerometer',
      'Warranty': '1 Year Standard Warranty'
    }
  },
  {
    id: 'prod-103',
    name: 'Apex Mechanical Gaming Keyboard',
    category: 'Electronics',
    price: 9999,
    rating: 4.7,
    stock: 24,
    image: 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=700&auto=format&fit=crop&q=80',
    description: 'Hot-swappable tactile switches, per-key RGB backlighting, durable aircraft-grade aluminum frame, and magnetic wrist rest.',
    featured: true,
    specs: {
      'Switch Type': 'Hot-swappable Brown Tactile',
      'Backlighting': '16.8M Color RGB',
      'Polling Rate': '1000Hz (1ms response)',
      'Cable': 'Detachable Braided USB-C',
      'Warranty': '2 Years Limited Warranty'
    }
  },
  {
    id: 'prod-104',
    name: 'Lumina Ergonomic Smart Desk Lamp',
    category: 'Accessories',
    price: 5999,
    rating: 4.6,
    stock: 5,
    image: 'https://images.unsplash.com/photo-1534073828943-f801091bb18c?w=700&auto=format&fit=crop&q=80',
    description: 'Glare-free smart LED task lighting with touch dimming, adjustable color temperature (2700K - 6500K), and built-in 15W wireless phone charger.',
    featured: false,
    specs: {
      'Brightness': '1200 Lumens Max',
      'Color Temp': '2700K - 6500K Adjustable',
      'Wireless Charging': '15W Qi Fast Charger',
      'Power Consumption': '18W',
      'Warranty': '1 Year Warranty'
    }
  },
  {
    id: 'prod-105',
    name: 'Veloce 4K Ultra-Wide Monitor 34"',
    category: 'Electronics',
    price: 49999,
    rating: 4.9,
    stock: 8,
    image: 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=700&auto=format&fit=crop&q=80',
    description: 'Curved IPS display with 144Hz refresh rate, HDR400 color fidelity, and USB-C 90W single-cable power delivery.',
    featured: true,
    specs: {
      'Resolution': '3440 x 1440 (UWQHD)',
      'Refresh Rate': '144Hz FreeSync Premium',
      'Curvature': '1900R',
      'Ports': '2x HDMI 2.1, 1x DP 1.4, 1x USB-C (90W)',
      'Warranty': '3 Years On-site Warranty'
    }
  },
  {
    id: 'prod-106',
    name: 'Pulse Pro Wireless Earbuds',
    category: 'Audio',
    price: 8999,
    rating: 4.4,
    stock: 2,
    image: 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=700&auto=format&fit=crop&q=80',
    description: 'Compact IPX7 waterproof wireless earbuds featuring deep bass response, spatial audio mode, and wireless charging case.',
    featured: false,
    specs: {
      'Waterproof': 'IPX7 Certified',
      'Playtime': '8h Earbuds + 24h Case',
      'Microphones': '4 Beamforming Mics with AI ENC',
      'Bluetooth': 'v5.3 Low Latency',
      'Warranty': '1 Year Replacement Warranty'
    }
  }
];

// Seed Customer Profile (Indian persona)
const DEFAULT_PROFILE = {
  name: 'Aarav Sharma',
  email: 'aarav.sharma@ecosystem.in',
  role: 'Verified VIP Customer',
  avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80',
  address: 'Flat 402, Cyber Heights, Electronic City, Bengaluru, Karnataka - 560100',
  phone: '+91 98765 43210',
  memberSince: 'March 2025'
};

// Seed Orders in INR
const DEFAULT_ORDERS = [
  {
    id: 'ORD-8942',
    date: '2026-10-21',
    timestamp: 1792610400000,
    status: 'Delivered',
    total: 19999,
    items: [
      {
        productId: 'prod-101',
        name: 'Aura Wireless Noise-Cancelling Headphones',
        price: 19999,
        quantity: 1
      }
    ]
  },
  {
    id: 'ORD-7619',
    date: '2026-10-15',
    timestamp: 1792092000000,
    status: 'Shipped',
    total: 9999,
    items: [
      {
        productId: 'prod-103',
        name: 'Apex Mechanical Gaming Keyboard',
        price: 9999,
        quantity: 1
      }
    ]
  }
];

// Seed Wishlist
const DEFAULT_WISHLIST = ['prod-101', 'prod-102'];

// Format currency helper (INR)
function formatINR(amount) {
  return '₹' + Number(amount).toLocaleString('en-IN');
}

// Core Store Implementation
const Store = {
  init() {
    if (!localStorage.getItem(STORAGE_KEYS.PRODUCTS)) {
      this.resetToDefaults();
    } else {
      if (!localStorage.getItem(STORAGE_KEYS.PROFILE)) {
        this.saveProfile(DEFAULT_PROFILE);
      }
      if (!localStorage.getItem(STORAGE_KEYS.ORDERS)) {
        this.saveOrders(DEFAULT_ORDERS);
      }
      if (!localStorage.getItem(STORAGE_KEYS.WISHLIST)) {
        this.saveWishlist(DEFAULT_WISHLIST);
      }
    }

    // Cross-tab synchronization listener
    window.addEventListener('storage', (e) => {
      if (Object.values(STORAGE_KEYS).includes(e.key)) {
        this.emit('ecosystem:state-change', {
          key: e.key,
          newValue: e.newValue ? JSON.parse(e.newValue) : null
        });
      }
    });
  },

  emit(eventName, detail = {}) {
    window.dispatchEvent(new CustomEvent(eventName, { detail }));
  },

  subscribe(callback) {
    const handler = (e) => callback(e.detail);
    window.addEventListener('ecosystem:state-change', handler);
    return () => window.removeEventListener('ecosystem:state-change', handler);
  },

  resetToDefaults() {
    this.saveProducts(DEFAULT_PRODUCTS);
    this.saveOrders(DEFAULT_ORDERS);
    this.saveWishlist(DEFAULT_WISHLIST);
    this.saveProfile(DEFAULT_PROFILE);
    this.emit('ecosystem:state-change', { action: 'reset' });
  },

  // Products CRUD
  getProducts() {
    try {
      const data = localStorage.getItem(STORAGE_KEYS.PRODUCTS);
      return data ? JSON.parse(data) : DEFAULT_PRODUCTS;
    } catch (err) {
      console.error('Failed to load products:', err);
      return DEFAULT_PRODUCTS;
    }
  },

  saveProducts(products) {
    localStorage.setItem(STORAGE_KEYS.PRODUCTS, JSON.stringify(products));
    this.emit('ecosystem:state-change', { type: 'products', payload: products });
  },

  getProductById(id) {
    const products = this.getProducts();
    return products.find(p => p.id === id) || null;
  },

  addProduct(productData) {
    const products = this.getProducts();
    const newProduct = {
      ...productData,
      id: 'prod-' + Date.now().toString(36),
      rating: parseFloat(productData.rating) || 4.8,
      stock: parseInt(productData.stock, 10) || 1,
      price: parseFloat(productData.price) || 0,
      specs: productData.specs || { 'Model Year': '2026', 'Warranty': '1 Year Standard Warranty' }
    };
    products.unshift(newProduct);
    this.saveProducts(products);
    return newProduct;
  },

  updateProduct(id, updatedFields) {
    const products = this.getProducts();
    const index = products.findIndex(p => p.id === id);
    if (index === -1) return null;

    products[index] = {
      ...products[index],
      ...updatedFields,
      price: parseFloat(updatedFields.price !== undefined ? updatedFields.price : products[index].price),
      stock: parseInt(updatedFields.stock !== undefined ? updatedFields.stock : products[index].stock, 10)
    };
    this.saveProducts(products);
    return products[index];
  },

  deleteProduct(id) {
    const products = this.getProducts();
    const filtered = products.filter(p => p.id !== id);
    this.saveProducts(filtered);

    // Also remove from wishlist if present
    if (this.isWishlisted(id)) {
      this.toggleWishlist(id);
    }
    return true;
  },

  // Wishlist
  getWishlist() {
    try {
      const data = localStorage.getItem(STORAGE_KEYS.WISHLIST);
      return data ? JSON.parse(data) : [];
    } catch {
      return [];
    }
  },

  saveWishlist(wishlistIds) {
    localStorage.setItem(STORAGE_KEYS.WISHLIST, JSON.stringify(wishlistIds));
    this.emit('ecosystem:state-change', { type: 'wishlist', payload: wishlistIds });
  },

  isWishlisted(productId) {
    const wishlist = this.getWishlist();
    return wishlist.includes(productId);
  },

  toggleWishlist(productId) {
    let wishlist = this.getWishlist();
    let added = false;
    if (wishlist.includes(productId)) {
      wishlist = wishlist.filter(id => id !== productId);
    } else {
      wishlist.push(productId);
      added = true;
    }
    this.saveWishlist(wishlist);
    return added;
  },

  // Orders
  getOrders() {
    try {
      const data = localStorage.getItem(STORAGE_KEYS.ORDERS);
      return data ? JSON.parse(data) : [];
    } catch {
      return [];
    }
  },

  saveOrders(orders) {
    localStorage.setItem(STORAGE_KEYS.ORDERS, JSON.stringify(orders));
    this.emit('ecosystem:state-change', { type: 'orders', payload: orders });
  },

  createOrder(items, totalAmount) {
    const orders = this.getOrders();
    const newOrder = {
      id: 'ORD-' + Math.floor(1000 + Math.random() * 9000),
      date: new Date().toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' }),
      timestamp: Date.now(),
      status: 'Processing',
      total: parseFloat(totalAmount),
      items: items
    };

    // Deduct stock for ordered items
    const products = this.getProducts();
    items.forEach(item => {
      const p = products.find(prod => prod.id === item.productId);
      if (p) {
        p.stock = Math.max(0, p.stock - (item.quantity || 1));
      }
    });

    this.saveProducts(products);
    orders.unshift(newOrder);
    this.saveOrders(orders);
    return newOrder;
  },

  // User Profile
  getProfile() {
    try {
      const data = localStorage.getItem(STORAGE_KEYS.PROFILE);
      return data ? JSON.parse(data) : DEFAULT_PROFILE;
    } catch {
      return DEFAULT_PROFILE;
    }
  },

  saveProfile(profile) {
    localStorage.setItem(STORAGE_KEYS.PROFILE, JSON.stringify(profile));
    this.emit('ecosystem:state-change', { type: 'profile', payload: profile });
  },

  // System Metrics
  getMetrics() {
    const products = this.getProducts();
    const orders = this.getOrders();
    const wishlist = this.getWishlist();

    const totalRevenue = orders.reduce((sum, o) => sum + (o.total || 0), 0);
    const lowStockCount = products.filter(p => p.stock <= 5).length;
    const totalInventoryCount = products.reduce((sum, p) => sum + (p.stock || 0), 0);

    return {
      totalProducts: products.length,
      totalInventory: totalInventoryCount,
      lowStockCount: lowStockCount,
      totalOrders: orders.length,
      totalRevenue: totalRevenue,
      wishlistCount: wishlist.length
    };
  }
};

// Initialize store immediately
Store.init();
