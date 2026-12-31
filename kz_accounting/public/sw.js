// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
// For license information, please see license.txt

self.addEventListener('install', (e) => {
  self.skipWaiting();
});
self.addEventListener('fetch', (e) => {
  e.respondWith(fetch(e.request));
});
