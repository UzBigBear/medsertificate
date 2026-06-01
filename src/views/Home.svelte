<script>
  import { navigate } from '../router.js';

  let searchId = '';

  function handleSearch() {
    if (searchId.trim()) {
      navigate(`/verify/${searchId.trim()}`);
    }
  }

  function goToLogin() {
    navigate('/login');
  }
</script>

<div class="landing-container fade-in">
  <div class="hero-section">
    <div class="medical-badge">
      <span class="pulse-dot"></span>
      Tizim Ish faoliyatida
    </div>
    
    <h1>QR-Kodli Tibbiy Ma'lumotnomalar Tizimi</h1>
    <p class="subtitle">
      Shifokorlar tomonidan berilgan kasallik va davolanish muddatini tasdiqlovchi rasmiy hujjatlarni onlayn tekshirish va shakllantirish milliy platformasi.
    </p>

    <!-- Search Box -->
    <div class="search-box glass-panel">
      <h3>Ma'lumotnomani tekshirish</h3>
      <p class="search-desc">Hujjatning haqiqiyligini tekshirish uchun uning unikal identifikator raqamini (ID) kiriting:</p>
      
      <form on:submit|preventDefault={handleSearch} class="search-form">
        <input 
          type="text" 
          placeholder="Masalan: 123e4567-e89b-12d3-a456-426614174000" 
          bind:value={searchId}
          class="form-input search-input"
        />
        <button type="submit" class="btn btn-primary search-btn">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          Tekshirish
        </button>
      </form>
    </div>

    <!-- Actions -->
    <div class="quick-actions">
      <button class="btn btn-secondary" on:click={goToLogin}>
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"></path><polyline points="10 17 15 12 10 7"></polyline><line x1="15" y1="12" x2="3" y2="12"></line></svg>
        Shifokorlar portaliga kirish
      </button>
    </div>
  </div>

  <!-- Features section -->
  <div class="features-grid">
    <div class="feature-card glass-panel">
      <div class="icon-wrapper cyan">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      </div>
      <h4>Soxtalashtirishdan himoya</h4>
      <p>Barcha ma'lumotnomalar markazlashgan JSON bazada saqlanadi va ularni o'zgartirib bo'lmaydi.</p>
    </div>

    <div class="feature-card glass-panel">
      <div class="icon-wrapper blue">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
      </div>
      <h4>Tezkor QR-kod skaneri</h4>
      <p>Smartfon kamerasi orqali QR-kodni skaner qilib, 1 soniyada hujjat haqiqiyligini tekshiring.</p>
    </div>

    <div class="feature-card glass-panel">
      <div class="icon-wrapper emerald">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
      </div>
      <h4>Qulay Davlat Integratsiyasi</h4>
      <p>Kasalxonalarning yagona reyestri orqali faqat ro'yxatdan o'tgan shifokorlar sertifikat berish huquqiga ega.</p>
    </div>
  </div>
</div>

<style>
  .landing-container {
    max-width: 1000px;
    margin: 0 auto;
    padding: 40px 20px;
  }

  .hero-section {
    text-align: center;
    margin-bottom: 60px;
  }

  .medical-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(6, 182, 212, 0.1);
    color: var(--accent-cyan);
    padding: 6px 16px;
    border-radius: 9999px;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 24px;
    border: 1px solid rgba(6, 182, 212, 0.2);
  }

  .pulse-dot {
    width: 8px;
    height: 8px;
    background-color: var(--accent-cyan);
    border-radius: 50%;
    display: inline-block;
    box-shadow: 0 0 8px var(--accent-cyan);
    animation: pulse 1.5s infinite;
  }

  @keyframes pulse {
    0% { transform: scale(0.9); opacity: 0.6; }
    50% { transform: scale(1.2); opacity: 1; box-shadow: 0 0 12px var(--accent-cyan); }
    100% { transform: scale(0.9); opacity: 0.6; }
  }

  h1 {
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 16px;
    background: linear-gradient(135deg, #ffffff 30%, #a5b4fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  .subtitle {
    font-size: 1.2rem;
    color: var(--text-secondary);
    max-width: 650px;
    margin: 0 auto 40px auto;
    line-height: 1.6;
  }

  .search-box {
    max-width: 650px;
    margin: 0 auto 30px auto;
    padding: 30px;
    text-align: left;
  }

  .search-box h3 {
    font-size: 1.25rem;
    margin-bottom: 8px;
    color: var(--text-primary);
  }

  .search-desc {
    font-size: 0.9rem;
    color: var(--text-secondary);
    margin-bottom: 20px;
  }

  .search-form {
    display: flex;
    gap: 12px;
  }

  .search-input {
    flex-grow: 1;
    font-size: 1rem;
    padding: 14px 20px;
  }

  .search-btn {
    white-space: nowrap;
    padding: 0 24px;
  }

  .quick-actions {
    display: flex;
    justify-content: center;
    gap: 16px;
  }

  .features-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-top: 20px;
  }

  @media (max-width: 768px) {
    .features-grid {
      grid-template-columns: 1fr;
    }
    
    .search-form {
      flex-direction: column;
    }
    
    h1 {
      font-size: 2rem;
    }
  }

  .feature-card {
    padding: 24px;
    text-align: left;
  }

  .icon-wrapper {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 16px;
  }

  .icon-wrapper.cyan {
    background: rgba(6, 182, 212, 0.1);
    color: var(--accent-cyan);
  }

  .icon-wrapper.blue {
    background: rgba(59, 130, 246, 0.1);
    color: var(--accent-blue);
  }

  .icon-wrapper.emerald {
    background: rgba(16, 185, 129, 0.1);
    color: var(--accent-emerald);
  }

  .feature-card h4 {
    font-size: 1.1rem;
    margin-bottom: 8px;
    color: var(--text-primary);
  }

  .feature-card p {
    font-size: 0.9rem;
    color: var(--text-secondary);
    line-height: 1.5;
  }
</style>
