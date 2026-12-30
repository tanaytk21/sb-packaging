/* SB Packaging — site scripts */

/* ---- Contact form settings ----
   To receive enquiries straight to your inbox, create a free form at
   https://formspree.io (or https://web3forms.com) and paste its endpoint URL below.
   While FORM_ENDPOINT is empty, the form opens the visitor's email app
   with the enquiry pre-filled and addressed to ENQUIRY_EMAIL. */
const FORM_ENDPOINT = "";
const ENQUIRY_EMAIL = "info@sbpackaging.in"; // TODO: replace with the real email

document.addEventListener("DOMContentLoaded", () => {
  // mobile menu
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
  }

  // reveal on scroll
  const items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add("in"));
  }

  // product gallery thumbnails
  const main = document.querySelector(".pd-gallery .main img");
  document.querySelectorAll(".pd-thumbs button").forEach((b) => {
    b.addEventListener("click", () => {
      main.src = b.dataset.src;
      document.querySelectorAll(".pd-thumbs button").forEach((x) => x.classList.remove("on"));
      b.classList.add("on");
    });
  });

  // year in footer
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  // contact form
  const form = document.getElementById("enquiry-form");
  if (!form) return;

  // preselect product from ?product=
  const pre = new URLSearchParams(location.search).get("product");
  if (pre) {
    const sel = form.querySelector("#product");
    [...sel.options].forEach((o) => { if (o.value === pre) sel.value = pre; });
  }

  const rules = {
    name: (v) => v.trim().length >= 2 || "Please enter your name",
    email: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || "Please enter a valid email",
    phone: (v) => /^[+\d][\d\s-]{8,15}$/.test(v.trim()) || "Please enter a valid phone number",
    product: (v) => v !== "" || "Please choose a product",
    message: (v) => v.trim().length >= 10 || "Please tell us a little more (10+ characters)",
  };

  const validate = () => {
    let ok = true;
    Object.entries(rules).forEach(([id, fn]) => {
      const input = form.querySelector("#" + id);
      const field = input.closest(".field");
      const res = fn(input.value);
      if (res !== true) {
        ok = false;
        field.classList.add("invalid");
        field.querySelector(".err").textContent = res;
      } else field.classList.remove("invalid");
    });
    return ok;
  };

  form.addEventListener("input", (e) => {
    const field = e.target.closest(".field");
    if (field && field.classList.contains("invalid")) validate();
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (form.querySelector("[name=_gotcha]").value) return; // spam honeypot
    if (!validate()) { form.querySelector(".invalid input, .invalid select, .invalid textarea")?.focus(); return; }

    const data = new FormData(form);
    const btn = form.querySelector("button[type=submit]");
    btn.disabled = true; btn.textContent = "Sending…";

    if (FORM_ENDPOINT) {
      try {
        const r = await fetch(FORM_ENDPOINT, { method: "POST", body: data, headers: { Accept: "application/json" } });
        if (!r.ok) throw new Error();
        showSuccess();
      } catch {
        btn.disabled = false; btn.textContent = "Send enquiry";
        alert("Sorry, something went wrong. Please call us or try again.");
      }
    } else {
      const body =
        `Name: ${data.get("name")}\nCompany: ${data.get("company") || "-"}\nEmail: ${data.get("email")}\n` +
        `Phone: ${data.get("phone")}\nProduct: ${data.get("product")}\nQuantity: ${data.get("quantity") || "-"}\n\n${data.get("message")}`;
      location.href = `mailto:${ENQUIRY_EMAIL}?subject=${encodeURIComponent("Website enquiry – " + data.get("product"))}&body=${encodeURIComponent(body)}`;
      showSuccess();
    }
  });

  function showSuccess() {
    form.style.display = "none";
    document.querySelector(".form-success").classList.add("show");
  }
});
