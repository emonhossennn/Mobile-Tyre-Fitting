(() => {
    const button = document.querySelector('.menu-toggle');
    const nav = document.querySelector('#navlinks');

    if (button && nav) {
        button.addEventListener('click', () => {
            const open = button.getAttribute('aria-expanded') === 'true';
            button.setAttribute('aria-expanded', String(!open));
            nav.classList.toggle('open', !open);
        });
    }

    const root = document.getElementById('enquiry');
    const form = document.getElementById('postcode-form');

    if (!root || !form) {
        return;
    }

    form.addEventListener('submit', (e) => {
        e.preventDefault();

        const input = document.getElementById('postcode');
        const message = form.querySelector('.form-message');
        const raw = input.value.trim().toUpperCase().replace(/\s+/g, '');

        if (!/^(?:GIR0AA|[A-Z]{1,2}\d[A-Z\d]?\d[A-Z]{2})$/.test(raw)) {
            message.textContent = 'Enter a valid UK postcode, e.g. E1 6AN.';
            input.focus();
            return;
        }

        const postcode = `${raw.slice(0, -3)} ${raw.slice(-3)}`;
        input.value = postcode;

        const text = `Hello Tee4Tyre, I need mobile assistance at ${postcode}. Please confirm availability and a quote. Vehicle: ____; tyre size: ____.`;
        const wa = root.dataset.whatsapp;
        const link = wa
            ? `https://wa.me/${wa}?text=${encodeURIComponent(text)}`
            : `tel:${root.dataset.phone}`;

        message.replaceChildren();

        const a = document.createElement('a');
        a.href = link;
        a.textContent = wa ? 'Continue on WhatsApp ↗' : 'Call Tee4Tyre';

        message.append(a);
        message.append(document.createTextNode(' — send your message to request assistance.'));

        document.dispatchEvent(
            new CustomEvent('tee4tyre:contact', {
                detail: wa ? 'whatsapp_click' : 'phone_click',
            })
        );

        window.location.href = link;
    });
})();