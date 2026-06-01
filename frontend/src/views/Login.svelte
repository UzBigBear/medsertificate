<script>
  import { navigate } from '../router.js';
  import { API_BASE } from '../config.js';

  let username = '';
  let password = '';
  let errorMsg = '';
  let isLoading = false;

  async function handleLogin() {
    errorMsg = '';
    isLoading = true;

    try {
      const response = await fetch(`${API_BASE}/api/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ username, password })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Kirishda xatolik yuz berdi');
      }

      // Success
      localStorage.setItem('med_token', data.token);
      localStorage.setItem('med_doctor', JSON.stringify(data.doctor));
      localStorage.setItem('med_hospital', JSON.stringify(data.hospital));

      navigate('/dashboard');
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isLoading = false;
    }
  }

  function goBack() {
    navigate('/');
  }
</script>

<div class="login-wrapper fade-in">
  <div class="login-card glass-panel">
    <div class="login-header">
      <div class="login-logo">
        <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"></path></svg>
        MedSertificate
      </div>
      <h2>Tizimga kirish</h2>
      <p class="login-subtitle">Shifokor yoki Administrator hisobingiz orqali kiring</p>
    </div>

    {#if errorMsg}
      <div class="error-alert">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
        <span>{errorMsg}</span>
      </div>
    {/if}

    <form on:submit|preventDefault={handleLogin}>
      <div class="form-group">
        <label class="form-label" for="username">Foydalanuvchi nomi (Username)</label>
        <input 
          type="text" 
          id="username"
          class="form-input" 
          placeholder="Masalan: anvar_karimov" 
          bind:value={username}
          required
          disabled={isLoading}
        />
      </div>

      <div class="form-group">
        <label class="form-label" for="password">Maxfiy parol (Password)</label>
        <input 
          type="password" 
          id="password"
          class="form-input" 
          placeholder="••••••••" 
          bind:value={password}
          required
          disabled={isLoading}
        />
      </div>

      <button type="submit" class="btn btn-primary w-full" disabled={isLoading}>
        {#if isLoading}
          <span class="spinner"></span> Kirilmoqda...
        {:else}
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"></path><polyline points="10 17 15 12 10 7"></polyline><line x1="15" y1="12" x2="3" y2="12"></line></svg>
          Tizimga kirish
        {/if}
      </button>
    </form>

    <div class="login-footer">
      <button class="btn btn-secondary w-full" on:click={goBack}>
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
        Bosh sahifaga qaytish
      </button>
    </div>
  </div>
</div>

<style>
  .login-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: calc(100vh - 120px);
    padding: 20px;
  }

  .login-card {
    width: 100%;
    max-width: 440px;
    padding: 40px 30px;
  }

  .login-header {
    text-align: center;
    margin-bottom: 30px;
  }

  .login-logo {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--accent-cyan);
    margin-bottom: 12px;
  }

  h2 {
    font-size: 1.75rem;
    font-weight: 700;
    margin-bottom: 6px;
    color: var(--text-primary);
  }

  .login-subtitle {
    font-size: 0.9rem;
    color: var(--text-secondary);
  }

  .error-alert {
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(244, 63, 94, 0.1);
    color: var(--accent-rose);
    border: 1px solid rgba(244, 63, 94, 0.2);
    padding: 12px 16px;
    border-radius: 10px;
    margin-bottom: 24px;
    font-size: 0.9rem;
  }

  .w-full {
    width: 100%;
  }

  .login-footer {
    margin-top: 20px;
    border-top: 1px solid var(--border-light);
    padding-top: 20px;
  }

  .spinner {
    width: 16px;
    height: 16px;
    border: 2px solid transparent;
    border-top-color: white;
    border-radius: 50%;
    display: inline-block;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to { transform: rotate(360deg); }
  }
</style>
