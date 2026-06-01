<script>
  import { onMount } from 'svelte';
  import { navigate } from '../router.js';
  import { API_BASE } from '../config.js';

  export let params = {}; // Contains { id } from router
  
  let certificateId = params.id || '';
  let certData = null;
  let doctorData = null;
  let hospitalData = null;
  
  let isLoading = true;
  let errorMsg = '';
  let isValid = false;

  onMount(async () => {
    if (!certificateId) {
      errorMsg = 'Hujjat ID ko\'rsatilmagan';
      isLoading = false;
      return;
    }
    await verifyCertificate();
  });

  async function verifyCertificate() {
    isLoading = true;
    errorMsg = '';
    isValid = false;
    
    try {
      const response = await fetch(`${API_BASE}/api/certificates/${certificateId}`);
      const data = await response.json();
      
      if (!response.ok) {
        throw new Error(data.detail || 'Sertifikat tekshiruvdan o\'tmadi');
      }
      
      certData = data.certificate;
      doctorData = data.doctor;
      hospitalData = data.hospital;
      isValid = data.valid;
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isLoading = false;
    }
  }

  function goHome() {
    navigate('/');
  }
</script>

<div class="verify-container fade-in">
  {#if isLoading}
    <div class="verify-card glass-panel loading-state">
      <span class="spinner"></span>
      <h3>Tizimdan tekshirilmoqda...</h3>
      <p>Iltimos, elektron yagona reyestrdan ma'lumot yuklanguncha kuting.</p>
    </div>
  {:else if isValid && certData}
    <!-- SUCCESS VERIFIED STATE -->
    <div class="verify-card glass-panel success-card">
      <div class="status-header">
        <div class="status-icon pulse-green">
          <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><polyline points="9 11 11 13 15 9"></polyline></svg>
        </div>
        <div class="status-badge-wrapper">
          <span class="badge badge-success">HAQIQIY / VERIFIED</span>
        </div>
        <h2>Ma'lumotnoma Tasdiqlandi</h2>
        <p class="verification-timestamp">Tekshirilgan vaqt: {new Date().toLocaleString()}</p>
      </div>

      <div class="verify-divider"></div>

      <div class="verification-details">
        <div class="details-section">
          <h4>Bemor Ma'lumotlari</h4>
          <div class="detail-row">
            <span class="detail-label">F.I.Sh. (Full Name):</span>
            <span class="detail-value text-highlight">{certData.patient_name}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Tashxis (Diagnosis):</span>
            <span class="detail-value">{certData.diagnosis}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Ozod etish muddati (Period):</span>
            <span class="detail-value text-highlight">{certData.start_date} dan {certData.end_date} gacha</span>
          </div>
        </div>

        <div class="details-section">
          <h4>Tibbiy Muassasa va Shifokor</h4>
          <div class="detail-row">
            <span class="detail-label">Tashkilot (Hospital):</span>
            <span class="detail-value">{hospitalData.name}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Manzil (Address):</span>
            <span class="detail-value text-muted">{hospitalData.address}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Shifokor (Doctor):</span>
            <span class="detail-value">{doctorData.name} ({doctorData.specialty})</span>
          </div>
        </div>

        <div class="details-section">
          <h4>Hujjat Tafsilotlari</h4>
          <div class="detail-row">
            <span class="detail-label">Hujjat ID (Reference):</span>
            <span class="detail-value mono-text">{certData.id}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Yaratilgan vaqt (Issued At):</span>
            <span class="detail-value">{new Date(certData.created_at).toLocaleString()}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Holati (Status):</span>
            <span class="detail-value text-emerald">FAOL (ACTIVE)</span>
          </div>
        </div>
      </div>

      <div class="verify-footer">
        <button class="btn btn-primary" on:click={goHome}>
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>
          Bosh sahifaga qaytish
        </button>
      </div>
    </div>
  {:else}
    <!-- FAILED / INVALID STATE -->
    <div class="verify-card glass-panel failure-card">
      <div class="status-header">
        <div class="status-icon pulse-red">
          <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
        </div>
        <div class="status-badge-wrapper">
          <span class="badge badge-danger">HAQIQIY EMAS / INVALID</span>
        </div>
        <h2>Tasdiqlanmadi</h2>
        <p class="verification-timestamp">Tekshirilgan vaqt: {new Date().toLocaleString()}</p>
      </div>

      <div class="verify-divider"></div>

      <div class="warning-box">
        <h4>Diqqat! Hujjat haqiqiyligi tasdiqlanmadi.</h4>
        <p>Ushbu ma'lumotnoma identifikatori yagona davlat tibbiy reyestrida ro'yxatga olinmagan yoki o'chirilgan bo'lishi mumkin. Soxta hujjatlardan ehtiyot bo'ling.</p>
        <div class="failed-id-row">
          <span>Qidirilgan ID:</span> <code class="mono-text">{certificateId}</code>
        </div>
      </div>

      <div class="verify-footer">
        <button class="btn btn-primary" on:click={goHome}>
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
          Qayta urinib ko'rish
        </button>
      </div>
    </div>
  {/if}
</div>

<style>
  .verify-container {
    max-width: 680px;
    margin: 40px auto;
    padding: 0 20px;
  }

  .verify-card {
    padding: 40px;
    text-align: center;
  }

  .loading-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 16px;
    color: var(--text-secondary);
    padding: 60px 20px;
  }

  .status-header h2 {
    font-size: 1.8rem;
    font-weight: 800;
    margin-top: 16px;
    color: var(--text-primary);
  }

  .verification-timestamp {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-top: 6px;
  }

  .status-icon {
    width: 72px;
    height: 72px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 16px;
  }

  .pulse-green {
    background: rgba(16, 185, 129, 0.15);
    color: var(--accent-emerald);
    box-shadow: var(--shadow-glow-emerald);
    border: 2px solid var(--accent-emerald);
  }

  .pulse-red {
    background: rgba(244, 63, 94, 0.15);
    color: var(--accent-rose);
    box-shadow: var(--shadow-glow-rose);
    border: 2px solid var(--accent-rose);
  }

  .status-badge-wrapper {
    margin-bottom: 8px;
  }

  .verify-divider {
    height: 1px;
    background: var(--border-light);
    margin: 30px 0;
  }

  .verification-details {
    text-align: left;
    display: flex;
    flex-direction: column;
    gap: 28px;
    margin-bottom: 40px;
  }

  .details-section h4 {
    font-size: 1rem;
    color: var(--accent-cyan);
    margin-bottom: 12px;
    border-left: 3px solid var(--accent-cyan);
    padding-left: 10px;
    font-weight: 700;
  }

  .detail-row {
    display: grid;
    grid-template-columns: 180px 1fr;
    padding: 8px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.02);
  }

  .detail-label {
    font-size: 0.9rem;
    color: var(--text-secondary);
    font-weight: 500;
  }

  .detail-value {
    font-size: 0.95rem;
    color: var(--text-primary);
    font-weight: 600;
  }

  .detail-value.text-highlight {
    color: var(--text-primary);
    font-weight: 700;
  }

  .detail-value.text-emerald {
    color: var(--accent-emerald);
    text-shadow: 0 0 10px rgba(16, 185, 129, 0.2);
  }

  .mono-text {
    font-family: monospace;
    color: var(--accent-cyan);
  }

  .text-muted {
    color: var(--text-muted);
  }

  .warning-box {
    text-align: left;
    background: rgba(244, 63, 94, 0.05);
    border: 1px solid rgba(244, 63, 94, 0.15);
    padding: 24px;
    border-radius: 12px;
    margin-bottom: 30px;
  }

  .warning-box h4 {
    color: var(--accent-rose);
    margin-bottom: 10px;
    font-size: 1.05rem;
    font-weight: 700;
  }

  .warning-box p {
    font-size: 0.9rem;
    color: var(--text-secondary);
    line-height: 1.5;
    margin-bottom: 16px;
  }

  .failed-id-row {
    font-size: 0.85rem;
    border-top: 1px dashed rgba(244, 63, 94, 0.2);
    padding-top: 12px;
    display: flex;
    gap: 10px;
  }

  .verify-footer {
    display: flex;
    justify-content: center;
  }

  .spinner {
    width: 32px;
    height: 32px;
    border: 3px solid transparent;
    border-top-color: var(--accent-cyan);
    border-radius: 50%;
    display: inline-block;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to { transform: rotate(360deg); }
  }

  @media (max-width: 576px) {
    .detail-row {
      grid-template-columns: 1fr;
      gap: 4px;
      padding: 10px 0;
    }
  }
</style>
