<script>
  import { onMount } from 'svelte';
  import { currentRoute, navigate } from './router.js';
  
  // Views
  import Home from './views/Home.svelte';
  import Login from './views/Login.svelte';
  import Dashboard from './views/Dashboard.svelte';
  import Admin from './views/Admin.svelte';
  import Verify from './views/Verify.svelte';

  let isLoggedIn = false;
  let isAdmin = false;
  let displayName = '';

  // Listen to local storage updates to show active session
  function checkLoginStatus() {
    const token = localStorage.getItem('med_token');
    const doctorStr = localStorage.getItem('med_doctor');
    
    isLoggedIn = !!token;
    
    if (isLoggedIn) {
      if (token === 'admin-token') {
        isAdmin = true;
        displayName = 'Administrator';
      } else {
        isAdmin = false;
        if (doctorStr) {
          const doc = JSON.parse(doctorStr);
          displayName = doc.name;
        } else {
          displayName = 'Shifokor';
        }
      }
    } else {
      isAdmin = false;
      displayName = '';
    }
  }

  // Check on mount and also subscribe to route changes to re-evaluate login status
  onMount(() => {
    checkLoginStatus();
  });

  currentRoute.subscribe(() => {
    checkLoginStatus();
  });

  function handleLogoClick() {
    navigate('/');
  }

  function handleNavDashboard() {
    if (isAdmin) {
      navigate('/admin');
    } else {
      navigate('/dashboard');
    }
  }

  function handleNavLogin() {
    navigate('/login');
  }

  function handleNavLogout() {
    localStorage.clear();
    checkLoginStatus();
    navigate('/');
  }
</script>

<div class="app-wrapper">
  <!-- Top Navigation Bar -->
  <nav class="nav-bar glass-panel no-print">
    <div class="logo-container" on:click={handleLogoClick}>
      <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"></path></svg>
      MedSertificate
    </div>
    
    <div class="nav-links">
      {#if isLoggedIn}
        <span class="welcome-text">Salom, {displayName}</span>
        <button class="btn btn-secondary btn-sm" on:click={handleNavDashboard}>Panel</button>
        <button class="btn btn-primary btn-sm" on:click={handleNavLogout}>Chiqish</button>
      {:else}
        <button class="btn btn-secondary btn-sm" on:click={handleNavLogin}>
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
          Kirish
        </button>
      {/if}
    </div>
  </nav>

  <!-- Route Switcher -->
  <main class="main-content">
    {#if $currentRoute.path === '/'}
      <Home />
    {:else if $currentRoute.path === '/login'}
      <Login />
    {:else if $currentRoute.path === '/dashboard'}
      <Dashboard />
    {:else if $currentRoute.path === '/admin'}
      <Admin />
    {:else if $currentRoute.path === '/verify'}
      <Verify params={$currentRoute.params} />
    {:else}
      <!-- 404/Fallback -->
      <Home />
    {/if}
  </main>
</div>

<style>
  .app-wrapper {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }

  .nav-bar {
    border-radius: 0 0 16px 16px;
    margin-bottom: 30px;
    position: sticky;
    top: 0;
    z-index: 100;
  }

  .nav-links {
    display: flex;
    align-items: center;
    gap: 12px;
  }

  .welcome-text {
    font-size: 0.9rem;
    color: var(--text-secondary);
    margin-right: 8px;
    font-weight: 500;
  }

  .main-content {
    flex-grow: 1;
    padding-bottom: 60px;
  }

  .btn-sm {
    padding: 8px 16px;
    font-size: 0.85rem;
  }
</style>
