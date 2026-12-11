if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/assets/kz_accounting/sw.js', { scope: '/' }).catch(() => {});
}
