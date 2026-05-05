function toggleMenu() {
    document.getElementById('navLinks').classList.toggle('open');
}

// highlight chef option on click
document.querySelectorAll('.chef-option').forEach(opt => {
    opt.addEventListener('click', () => {
        document.querySelectorAll('.chef-option-content').forEach(c => c.parentElement.classList.remove('selected'));
        opt.classList.add('selected');
    });
});

// auto-dismiss flash messages
setTimeout(() => {
    document.querySelectorAll('.flash').forEach(el => {
        el.style.transition = 'opacity .5s';
        el.style.opacity = '0';
        setTimeout(() => el.remove(), 500);
    });
}, 4000);
