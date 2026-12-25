(() => {
    "use strict";
    const menu = document.querySelector(".menu");
    const nav = document.querySelector("nav");
    const locale = document.querySelector(".locale");
    function toggleNav(open) {
        menu.setAttribute("aria-expanded", String(open));
        nav.classList.toggle("open", open);
    }

    menu.addEventListener("click", () => toggleNav(!nav.classList.contains("open")));
    document.addEventListener("click", event => {
        if (!menu.contains(event.target)) toggleNav(false);
        if (!locale.contains(event.target)) locale.open = false;
    });
    document.addEventListener("keydown", event => {
        if (event.key !== "Escape") return;
        if (locale.open) locale.querySelector("summary").focus();
        if (nav.classList.contains("open")) menu.focus();
        locale.open = false;
        toggleNav(false);
    });
    document.querySelector("header").addEventListener("focusout", event => {
        if (event.relatedTarget && !event.currentTarget.contains(event.relatedTarget)) {
            locale.open = false;
            toggleNav(false);
        }
    });
    document.documentElement.classList.add("js");

    const tables = [...document.querySelectorAll(".choices a")];
    const label = document.querySelector(".surface");
    const device = document.querySelector(".device");
    const screen = document.querySelector("#shot");
    const caption = screen.alt.split(" · ")[0];
    const modal = document.querySelector("dialog");
    const large = modal.querySelector("img");
    let current = 0;

    function choose(index) {
        tables[current].removeAttribute("aria-current");
        current = (index + tables.length) % tables.length;
        const table = tables[current];
        table.setAttribute("aria-current", "true");
        screen.src = device.href = table.href;
        label.textContent = table.title;
        screen.alt = caption + " · " + table.title;
        if (modal.open) enlarge();
    }

    function enlarge() {
        large.src = screen.src;
        large.alt = screen.alt;
        if (!modal.open) modal.showModal();
    }

    tables.forEach((table, i) => table.addEventListener("click", event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        choose(i);
    }));
    document.querySelector(".switcher").hidden = false;
    document.querySelectorAll("[data-step]").forEach(button => {
        button.addEventListener("click", () => choose(current + Number(button.dataset.step)));
    });
    document.addEventListener("keydown", event => {
        if (!modal.open && !event.target.closest(".gallery")) return;
        if (event.altKey || event.ctrlKey || event.metaKey) return;
        if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
        event.preventDefault();
        choose(current + (event.key === "ArrowRight" ? 1 : -1));
        if (event.target.closest(".choices")) tables[current].focus();
    });
    device.addEventListener("click", event => {
        if (!modal.showModal || event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        enlarge();
    });
    modal.querySelector(".close").addEventListener("click", () => modal.close());
    modal.addEventListener("click", event => {
        if (event.target === modal) modal.close();
    });
})();
