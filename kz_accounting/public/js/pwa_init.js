(function() {
    if (!document.querySelector('link[rel="manifest"]')) {
        const link = document.createElement('link');
        link.rel = 'manifest';
        link.href = '/assets/kz_accounting/manifest.json';
        document.head.appendChild(link);

        const appleIcon = document.createElement('link');
        appleIcon.rel = 'apple-touch-icon';
        appleIcon.href = '/assets/kz_accounting/images/icon-192.png';
        document.head.appendChild(appleIcon);

        const metaWebApp = document.createElement('meta');
        metaWebApp.name = 'apple-mobile-web-app-capable';
        metaWebApp.content = 'yes';
        document.head.appendChild(metaWebApp);
    }
})();
