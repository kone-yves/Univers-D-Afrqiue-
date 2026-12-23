// Navigation Scroll Effect
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Animation Triggers
const animateOnScroll = () => {
    const elements = document.querySelectorAll('.animate-pop-in, .animate-slide-left, .animate-slide-right, .animate-slide-up');
    
    elements.forEach(element => {
        const elementPosition = element.getBoundingClientRect().top;
        const screenPosition = window.innerHeight / 1.3;
        
        if (elementPosition < screenPosition) {
            element.style.opacity = '1';
        }
    });
};

window.addEventListener('scroll', animateOnScroll);
window.addEventListener('load', animateOnScroll);

// Mobile Menu Toggle
const burger = document.querySelector('.burger');
const navLinks = document.querySelector('.nav-links');

burger.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    burger.classList.toggle('toggle');
});

// Culture Slider (Exemple simple)
const cultureSlider = document.querySelector('.culture-slider');
const cultures = [
    { img: 'keneya/pRq.jpg', title: 'Peuple Maasaï', desc: 'Gardiens des traditions en Afrique de l\'Est' },
    { img: 'Togo/TOGO.jpg', title: 'Peuple togolais', desc: 'Traditions riches d\'Afrique de l\'Ouest' },
    { img: 'afriquedusud/culAS2.jpg', title: 'Culture sud-africaine', desc: 'Un héritage culturel diversifié' }
];

cultures.forEach(culture => {
    const slide = document.createElement('div');
    slide.className = 'culture-slide';
    slide.innerHTML = `
        <img src="${culture.img}" alt="${culture.title}">
        <h3>${culture.title}</h3>
        <p>${culture.desc}</p>
    `;
    cultureSlider.appendChild(slide);
});

// Ajouter ici un carousel JavaScript plus avancé si besoin