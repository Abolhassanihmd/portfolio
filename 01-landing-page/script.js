// ============================================================
// لندینگ پیج رایکا — اسکریپت تعاملی
// شامل: هدر چسبان، منوی موبایل، انیمیشن اسکرول،
// شمارنده آمار و اعتبارسنجی فرم تماس
// ============================================================

// ---------- ۱) هدر چسبان هنگام اسکرول ----------
const header = document.getElementById("header");

window.addEventListener("scroll", () => {
  if (window.scrollY > 60) {
    header.classList.add("scrolled");
  } else {
    header.classList.remove("scrolled");
  }
});

// ---------- ۲) منوی همبرگری موبایل ----------
const hamburger = document.getElementById("hamburger");
const navMenu = document.getElementById("navMenu");

hamburger.addEventListener("click", () => {
  hamburger.classList.toggle("active");
  navMenu.classList.toggle("open");
});

// با کلیک روی هر لینک، منوی موبایل بسته شود
document.querySelectorAll(".nav-link").forEach((link) => {
  link.addEventListener("click", () => {
    hamburger.classList.remove("active");
    navMenu.classList.remove("open");
  });
});

// ---------- ۳) انیمیشن ظاهر شدن عناصر هنگام اسکرول ----------
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.15 }
);

document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

// ---------- ۴) شمارنده متحرک آمار ----------
const toPersianDigits = (num) =>
  String(num).replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[d]);

const animateCounter = (el) => {
  const target = parseInt(el.dataset.count, 10);
  const duration = 1800; // میلی‌ثانیه
  const startTime = performance.now();

  const step = (now) => {
    const progress = Math.min((now - startTime) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3); // ease-out cubic
    el.textContent = toPersianDigits(Math.floor(eased * target).toLocaleString("en-US"));
    if (progress < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
};

const counterObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        animateCounter(entry.target);
        counterObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.6 }
);

document.querySelectorAll(".stat-number").forEach((el) => counterObserver.observe(el));

// ---------- ۵) اعتبارسنجی و ارسال فرم تماس ----------
const form = document.getElementById("contactForm");
const successBox = document.getElementById("formSuccess");

const validators = {
  name: (value) => value.trim().length >= 2,
  email: (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim()),
  message: (value) => value.trim().length >= 5,
};

form.addEventListener("submit", (e) => {
  e.preventDefault();
  let isValid = true;

  // بررسی تک‌تک فیلدها
  Object.keys(validators).forEach((fieldName) => {
    const input = form.elements[fieldName];
    const group = input.closest(".form-group");
    const valid = validators[fieldName](input.value);

    if (valid) {
      group.classList.remove("invalid");
    } else {
      group.classList.add("invalid");
      isValid = false;
    }
  });

  // اگر همه چیز معتبر بود → نمایش پیام موفقیت و ریست فرم
  if (isValid) {
    form.reset();
    successBox.classList.add("show");
    setTimeout(() => successBox.classList.remove("show"), 5000);

    // در پروژه واقعی اینجا داده‌ها با fetch() به سرور ارسال می‌شود:
    // fetch("/api/contact", { method: "POST", body: new FormData(form) })
  }
});

// پاک کردن حالت خطا وقتی کاربر دوباره تایپ می‌کند
form.querySelectorAll("input, textarea").forEach((input) => {
  input.addEventListener("input", () => {
    input.closest(".form-group").classList.remove("invalid");
  });
});

// ---------- ۶) سبد خرید دمو ----------
let cartCount = 0;
const addToCartBtn = document.getElementById("addToCartBtn");
const cartCountEl = document.getElementById("cartCount");
const cartToast = document.getElementById("cartToast");
let toastTimer = null;

addToCartBtn.addEventListener("click", () => {
  cartCount++;
  cartCountEl.textContent = toPersianDigits(cartCount);

  // نمایش پیام تأیید کوتاه
  cartToast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => cartToast.classList.remove("show"), 2500);

  // انیمیشن کوچک روی دکمه
  addToCartBtn.style.transform = "scale(0.95)";
  setTimeout(() => (addToCartBtn.style.transform = ""), 150);
});

