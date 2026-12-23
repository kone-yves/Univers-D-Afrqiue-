const africaMap = document.querySelector("#africa-map");

if (
    africaMap &&
    "IntersectionObserver" in window &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches
) {
    const countries = africaMap.querySelectorAll("a");
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });

    countries.forEach((country, index) => {
        country.style.setProperty("--reveal-delay", `${Math.min(index * 35, 420)}ms`);
        observer.observe(country);
    });

    africaMap.classList.add("scroll-reveal-enabled");
}
