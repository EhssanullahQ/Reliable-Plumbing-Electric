mark = '<svg viewBox="0 0 50 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path fill="#ffbf16" d="M30 0C22 13 1 26 1 41a24 23 0 0 0 48 0C49 27 32 14 30 0Z"/><path fill="#081f40" d="M33 15 14 43h11l-5 17 18-27H27Z"/></svg>'
paths={
'phone':'<path d="M20.3 14.7 16 13a1.5 1.5 0 0 0-1.7.5l-1.5 1.9A16 16 0 0 1 6.9 9.6l1.9-1.5a1.5 1.5 0 0 0 .5-1.7L7.5 2.6a1.5 1.5 0 0 0-1.7-.9l-3 .7A1.7 1.7 0 0 0 1.5 4a19 19 0 0 0 18.4 18 1.7 1.7 0 0 0 1.6-1.4l.5-3.7a2.1 2.1 0 0 0-1.7-2.2Z"/>',
'plumbing':'<path d="M2 8v9m1-7h5l2-2h5l2 2h1a4 4 0 0 1 4 4v2h-5v-1h-2l-1 1h-3l-2-1H3m9-7V4M8 4h8M19 18.5s-1.5 1.6-1.5 2.5a1.5 1.5 0 0 0 3 0c0-.9-1.5-2.5-1.5-2.5Z"/>',
'electrical':'<path d="M14 1 3.5 14H11L10 23l10.5-13H13Z"/>',
'drainage':'<path d="M2 3h9v4H2zM4 7v5a8 8 0 0 0 8 8h5M9 7v5a3 3 0 0 0 3 3h5m0-2h4v9h-4zm-.5-11s-3 3.9-3 5.5a3 3 0 0 0 6 0c0-1.6-3-5.5-3-5.5Z"/>',
'bathrooms':'<path d="M2 12h20v2a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5zM6 19l-1 2m13-2 1 2M4 12V5a3 3 0 0 1 5-2l1 1m-2 2 4-4m0 5h.1M15 9h.1m0-4h.1m3 2h.1"/>',
'building':'<path d="M1 11 12 2l11 9m-3-2v12H4V9m5 12v-8h6v8M16 5V3h4v6"/>',
'alert':'<path d="M5 17v-5a7 7 0 1 1 14 0v5M3 17h18v4H3zm6-5a3 3 0 0 1 3-3m0-8v1M2 4l1.6 1.6M22 4l-1.6 1.6M1 11h1m20 0h1"/>',
'search':'<circle cx="10" cy="10" r="7.5"/><path d="m16 16 6 6"/>',
'pin':'<path d="M20.5 9.7C20.5 15 12 22.5 12 22.5S3.5 15 3.5 9.7a8.5 8.5 0 1 1 17 0Z"/><circle cx="12" cy="9.5" r="3" class="accent"/>',
'award':'<path d="m6.5 14-2 8 4-1 2 2 1.5-6 1.5 6 2-2 4 1-2-8"/><circle cx="12" cy="9" r="8"/><path d="m12 4 1.45 3 3.3.5-2.4 2.3.6 3.2L12 11.5 9 13l.6-3.2-2.4-2.3 3.3-.5Z" class="accent"/>',
'doc':'<rect x="4" y="3.5" width="16" height="19" rx="2"/><rect x="8" y="1" width="8" height="5" rx="1" fill="white"/><path d="M8 13.5l3 3 5-6" class="accent"/>',
'team':'<path d="M2 22v-9l6-5 6 5v9H2zm5 0v-5h2v5m5 0h8V2H10v5M14 6h.1m4 0h.1M14 9.5h.1m4 0h.1M18 13h.1M18 17h.1"/>',
'calendar':'<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M7 2v5M17 2v5M3 10h18M8.5 15.5l2.5 2 4-4"/>',
'chevron':'<path d="m6 9 6 6 6-6" stroke-width="2.3"/>',
'menu':'<path d="M2 5h20M2 12h20M2 19h20"/>',
'close':'<path d="M5 5l14 14M19 5 5 19"/>',
'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/>',
'message':'<path d="M3 20V6a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H7l-4 3Z"/><path d="M7 9h10M7 13h6"/>',
'check':'<path d="m4 12 5 5L20 6"/>',
'tools':'<path d="m13.5 6.5 4 4 4.5-4.4a6.5 6.5 0 0 1-8.6 8.5l-6.6 6.6a2.9 2.9 0 0 1-4-4l6.6-6.6a6.5 6.5 0 0 1 8.5-8.5Z"/>'
}
def i(name):
 return f'<svg class="icon {name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'
