import { writable } from 'svelte/store';

export const currentRoute = writable({
  path: '/',
  params: {}
});

export function parseRoute() {
  const hash = window.location.hash.slice(1) || '/';
  
  if (hash.startsWith('/verify/')) {
    const id = hash.replace('/verify/', '');
    currentRoute.set({ path: '/verify', params: { id } });
  } else {
    currentRoute.set({ path: hash, params: {} });
  }
}

// Register listeners
if (typeof window !== 'undefined') {
  window.addEventListener('hashchange', parseRoute);
  parseRoute();
}

export function navigate(path) {
  window.location.hash = path;
}
