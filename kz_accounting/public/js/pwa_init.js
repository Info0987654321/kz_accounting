// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
// For license information, please see license.txt

if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/assets/kz_accounting/sw.js', { scope: '/' }).catch(() => {});
}
