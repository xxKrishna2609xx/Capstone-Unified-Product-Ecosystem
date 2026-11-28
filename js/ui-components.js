/**
 * ==========================================================================
 * UNIFIED PRODUCT EXPERIENCE ECOSYSTEM - UI COMPONENTS & HELPERS
 * ==========================================================================
 * Manages toast notifications, accessible modals, themes, and shared navbar.
 */

// Theme Management
const Theme = {
  KEY: 'eco_theme_inr_mode',

  init() {
    const saved = localStorage.getItem(this.KEY) || 'light';
    this.apply(saved);

    const toggleBtn = document.getElementById('theme-toggle');
    if (toggleBtn) {
      toggleBtn.addEventListener('click', () => this.toggle());
    }
  },

  apply(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem(this.KEY, theme);
    const toggleBtn = document.getElementById('theme-toggle');
    if (toggleBtn) {
      toggleBtn.innerHTML = theme === 'dark' ? '☀️' : '🌙';
      toggleBtn.setAttribute('title', theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode');
    }
  },

  toggle() {
    const current = document.documentElement.getAttribute('data-theme') || 'light';
    const next = current === 'dark' ? 'light' : 'dark';
    this.apply(next);
  }
};

// Toast Notifications
function showToast(message, type = 'info', duration = 3500) {
  let container = document.getElementById('toast-container');
  if (!container) {
    container = document.createElement('div');
    container.id = 'toast-container';
    document.body.appendChild(container);
  }

  const icons = {
    success: '✅',
    danger: '❌',
    warning: '⚠️',
    info: 'ℹ️'
  };

  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.innerHTML = `
    <span style="font-size: 1.2rem;">${icons[type] || 'ℹ️'}</span>
    <div style="flex: 1; font-size: 0.9rem; font-weight: 500;">${message}</div>
    <button style="background: none; border: none; cursor: pointer; color: inherit; font-size: 1.1rem; opacity: 0.7;" onclick="this.parentElement.remove()">✕</button>
  `;

  container.appendChild(toast);

  setTimeout(() => {
    toast.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(20px)';
    setTimeout(() => toast.remove(), 300);
  }, duration);
}

// Modal Helpers
function openModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  }
}

function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.classList.remove('active');
    document.body.style.overflow = '';
  }
}

// Global Quick Buy action
function quickBuyProduct(productId) {
  const product = Store.getProductById(productId);
  if (!product) {
    showToast('Product not found in catalog!', 'danger');
    return;
  }

  if (product.stock <= 0) {
    showToast('Sorry, this product is currently out of stock!', 'warning');
    return;
  }

  const confirmed = confirm(`Confirm immediate order for "${product.name}" at ₹${Number(product.price).toLocaleString('en-IN')}?`);
  if (!confirmed) return;

  const order = Store.createOrder([
    {
      productId: product.id,
      name: product.name,
      price: product.price,
      quantity: 1
    }
  ], product.price);

  showToast(`Order #${order.id} placed successfully! Check your Dashboard.`, 'success');
}

// Update navbar badges (wishlist count)
function updateNavbarIndicators() {
  const wishlistCount = Store.getWishlist().length;
  const badge = document.getElementById('nav-wishlist-count');
  if (badge) {
    badge.textContent = wishlistCount;
    badge.style.display = wishlistCount > 0 ? 'inline-flex' : 'none';
  }
}

// Shared Initialization
document.addEventListener('DOMContentLoaded', () => {
  Theme.init();
  updateNavbarIndicators();

  // Mobile navigation hamburger toggle
  const mobileToggle = document.getElementById('mobile-toggle');
  const navLinks = document.getElementById('nav-links');
  if (mobileToggle && navLinks) {
    mobileToggle.addEventListener('click', () => {
      navLinks.classList.toggle('show');
    });
  }

  // Close modals on backdrop click
  document.querySelectorAll('.modal-backdrop').forEach(backdrop => {
    backdrop.addEventListener('click', (e) => {
      if (e.target === backdrop) {
        backdrop.classList.remove('active');
        document.body.style.overflow = '';
      }
    });
  });

  // Re-sync on store state change
  Store.subscribe(() => {
    updateNavbarIndicators();
  });
});
