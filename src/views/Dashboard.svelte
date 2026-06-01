<script>
  import { onMount } from 'svelte';
  import { navigate } from '../router.js';
  import { API_BASE } from '../config.js';
  import QRCode from 'qrcode';

  let doctor = null;
  let hospital = null;
  let token = null;

  let certificates = [];
  let isLoading = true;
  let errorMsg = '';

  // Form Fields
  let showCreateModal = false;
  let patientName = '';
  let diagnosis = '';
  let startDate = '';
  let endDate = '';
  let notes = '';
  let isSubmitting = false;

  // Selected Certificate for View/Print
  let selectedCert = null;
  let qrCodeUrl = '';

  onMount(async () => {
    token = localStorage.getItem('med_token');
    const doctorStr = localStorage.getItem('med_doctor');
    const hospitalStr = localStorage.getItem('med_hospital');

    if (!token || !doctorStr || !hospitalStr) {
      // Not logged in
      navigate('/login');
      return;
    }

    doctor = JSON.parse(doctorStr);
    hospital = JSON.parse(hospitalStr);

    await fetchCertificates();
  });

  async function fetchCertificates() {
    isLoading = true;
    errorMsg = '';
    try {
      const response = await fetch(`${API_BASE}/api/certificates`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'Ma\'lumotnomalarni yuklashda xatolik');
      }
      certificates = data;
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isLoading = false;
    }
  }

  async function handleCreateCertificate() {
    isSubmitting = true;
    errorMsg = '';

    try {
      const response = await fetch(`${API_BASE}/api/certificates`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          patient_name: patientName,
          diagnosis: diagnosis,
          start_date: startDate,
          end_date: endDate,
          notes: notes
        })
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'Ma\'lumotnoma yaratishda xatolik');
      }

      // Reset form
      patientName = '';
      diagnosis = '';
      startDate = '';
      endDate = '';
      notes = '';
      showCreateModal = false;

      // Refresh list
      await fetchCertificates();
      
      // Open the newly created certificate details
      viewCertificate(data.certificate);

    } catch (err) {
      errorMsg = err.message;
    } finally {
      isSubmitting = false;
    }
  }

  async function viewCertificate(cert) {
    selectedCert = cert;
    
    // Generate verification link using hash router
    const verificationUrl = `${window.location.origin}/#/verify/${cert.id}`;
    
    try {
      qrCodeUrl = await QRCode.toDataURL(verificationUrl, {
        width: 180,
        margin: 1,
        color: {
          dark: '#0f172a',
          light: '#ffffff'
        }
      });
    } catch (err) {
      console.error('QR code generation error:', err);
    }
  }

  function closeCertModal() {
    selectedCert = null;
    qrCodeUrl = '';
  }

  function printCert() {
    window.print();
  }

  function handleLogout() {
    localStorage.clear();
    navigate('/');
  }
</script>

{#if doctor}
  <div class="dashboard-container fade-in">
    <!-- Header -->
    <header class="dashboard-header glass-panel">
      <div class="header-info">
        <span class="hospital-name">{hospital.name}</span>
        <div class="doctor-meta">
          <span class="doctor-badge">Shifokor</span>
          <h3>{doctor.name}</h3>
          <span class="specialty">({doctor.specialty})</span>
        </div>
      </div>
      <div class="header-actions">
        <button class="btn btn-primary" on:click={() => showCreateModal = true}>
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
          Yangi ma'lumotnoma
        </button>
        <button class="btn btn-secondary" on:click={handleLogout}>
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
          Chiqish
        </button>
      </div>
    </header>

    {#if errorMsg}
      <div class="error-alert">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
        <span>{errorMsg}</span>
      </div>
    {/if}

    <!-- Certificate List -->
    <div class="list-section glass-panel">
      <div class="section-header">
        <h2>Yaratilgan ma'lumotnomalar</h2>
        <span class="count-badge">{certificates.length} ta hujjat</span>
      </div>

      {#if isLoading}
        <div class="loader-wrapper">
          <span class="spinner"></span> Yuklanmoqda...
        </div>
      {:else if certificates.length === 0}
        <div class="empty-state">
          <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
          <p>Hozircha hech qanday ma'lumotnoma yaratilmagan.</p>
          <button class="btn btn-primary btn-sm" on:click={() => showCreateModal = true}>Birinchi ma'lumotnomani yaratish</button>
        </div>
      {:else}
        <div class="table-container">
          <table class="custom-table">
            <thead>
              <tr>
                <th>Bemor F.I.Sh.</th>
                <th>Tashxis</th>
                <th>Boshlanish sanasi</th>
                <th>Tugash sanasi</th>
                <th>Harakatlar</th>
              </tr>
            </thead>
            <tbody>
              {#each certificates as cert}
                <tr>
                  <td class="patient-name-cell">{cert.patient_name}</td>
                  <td><span class="diagnosis-text">{cert.diagnosis}</span></td>
                  <td>{cert.start_date}</td>
                  <td>{cert.end_date}</td>
                  <td>
                    <button class="btn btn-secondary btn-sm" on:click={() => viewCertificate(cert)}>
                      <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                      Ko'rish / QR
                    </button>
                  </td>
                </tr>
              {/each}
            </tbody>
          </table>
        </div>
      {/if}
    </div>
  </div>
{/if}

<!-- CREATE CERTIFICATE MODAL -->
{#if showCreateModal}
  <div class="modal-backdrop fade-in" on:click={() => showCreateModal = false}>
    <div class="modal-content glass-panel" on:click|stopPropagation>
      <div class="modal-header">
        <h2>Yangi ma'lumotnoma yaratish</h2>
        <button class="close-btn" on:click={() => showCreateModal = false}>&times;</button>
      </div>
      
      <form on:submit|preventDefault={handleCreateCertificate}>
        <div class="form-group">
          <label class="form-label" for="patient_name">Bemorning Familiyasi, Ismi, Sharif (F.I.Sh.)</label>
          <input 
            type="text" 
            id="patient_name" 
            class="form-input" 
            placeholder="Masalan: Karimov Farrux Anvarovich" 
            bind:value={patientName}
            required
            disabled={isSubmitting}
          />
        </div>

        <div class="form-group">
          <label class="form-label" for="diagnosis">Kasallik tashxisi / Sababi</label>
          <input 
            type="text" 
            id="diagnosis" 
            class="form-input" 
            placeholder="Masalan: O'tkir respirator virusli infeksiya (O'RVI)" 
            bind:value={diagnosis}
            required
            disabled={isSubmitting}
          />
        </div>

        <div class="grid-cols-2">
          <div class="form-group">
            <label class="form-label" for="start_date">Ozod etish / Davolanish boshlanishi</label>
            <input 
              type="date" 
              id="start_date" 
              class="form-input" 
              bind:value={startDate}
              required
              disabled={isSubmitting}
            />
          </div>

          <div class="form-group">
            <label class="form-label" for="end_date">Ozod etish / Davolanish tugashi</label>
            <input 
              type="date" 
              id="end_date" 
              class="form-input" 
              bind:value={endDate}
              required
              disabled={isSubmitting}
            />
          </div>
        </div>

        <div class="form-group">
          <label class="form-label" for="notes">Qo'shimcha izohlar (ixtiyoriy)</label>
          <textarea 
            id="notes" 
            class="form-input text-area" 
            placeholder="Tavsiyalar yoki qo'shimcha ma'lumot..."
            bind:value={notes}
            disabled={isSubmitting}
          ></textarea>
        </div>

        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" on:click={() => showCreateModal = false} disabled={isSubmitting}>Bekor qilish</button>
          <button type="submit" class="btn btn-primary" disabled={isSubmitting}>
            {#if isSubmitting}
              <span class="spinner"></span> Yaratilmoqda...
            {:else}
              Shakllantirish va Saqlash
            {/if}
          </button>
        </div>
      </form>
    </div>
  </div>
{/if}

<!-- CERTIFICATE VIEW / PRINT MODAL -->
{#if selectedCert}
  <div class="modal-backdrop fade-in" on:click={closeCertModal}>
    <div class="modal-content cert-view-modal glass-panel" on:click|stopPropagation>
      <div class="modal-header no-print">
        <h2>Ma'lumotnoma hujjat ko'rinishi</h2>
        <button class="close-btn" on:click={closeCertModal}>&times;</button>
      </div>

      <!-- Printable Certificate layout -->
      <div class="certificate-paper" id="printable-cert">
        <div class="cert-watermark">TASDIQLANGAN</div>
        
        <div class="cert-header">
          <div class="cert-coat">
            <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
          </div>
          <div class="cert-title-block">
            <h3>O'ZBEKISTON RESPUBLIKASI SOG'LIQNI SAQLASH VAZIRLIGI</h3>
            <h4>{selectedCert.hospital_name || hospital.name}</h4>
          </div>
        </div>

        <div class="cert-divider"></div>

        <h2 class="cert-main-title">TIBBIY MA'LUMOTNOMA (CERTIFICATE)</h2>
        <p class="cert-id-tag">Hujjat ID: <span>{selectedCert.id}</span></p>

        <div class="cert-body">
          <div class="info-row">
            <span class="info-label">Bemor (Patient):</span>
            <span class="info-value highlight">{selectedCert.patient_name}</span>
          </div>

          <div class="info-row">
            <span class="info-label">Kasallik tashxisi (Diagnosis):</span>
            <span class="info-value">{selectedCert.diagnosis}</span>
          </div>

          <div class="info-row">
            <span class="info-label">Ozod etish muddati (Duration):</span>
            <span class="info-value highlight">{selectedCert.start_date} dan {selectedCert.end_date} gacha</span>
          </div>

          {#if selectedCert.notes}
            <div class="info-row">
              <span class="info-label">Qo'shimcha izohlar (Notes):</span>
              <span class="info-value note-value">{selectedCert.notes}</span>
            </div>
          {/if}

          <div class="info-row mt-4">
            <span class="info-label">Tasdiqlovchi shifokor (Doctor):</span>
            <span class="info-value">{selectedCert.doctor_name || doctor.name} ({selectedCert.doctor_specialty || doctor.specialty})</span>
          </div>
        </div>

        <div class="cert-footer">
          <div class="signatures">
            <div class="signature-line">
              <p class="sign-title">Bosh shifokor imzosi</p>
              <div class="line"></div>
            </div>
            <div class="signature-line">
              <p class="sign-title">M.O'. (Muhr o'rni)</p>
              <div class="seal-placeholder">
                <svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v8"></path><path d="M8 12h8"></path></svg>
              </div>
            </div>
          </div>
          
          <div class="qr-block">
            {#if qrCodeUrl}
              <img src={qrCodeUrl} alt="Verification QR Code" class="qr-image" />
            {/if}
            <p class="qr-tip">Haqiqiyligini tekshirish uchun skaner qiling</p>
          </div>
        </div>
      </div>

      <div class="modal-footer no-print">
        <button class="btn btn-secondary" on:click={closeCertModal}>Yopish</button>
        <button class="btn btn-success" on:click={printCert}>
          <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 6 2 18 2 18 9"></polyline><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><rect x="6" y="14" width="12" height="8"></rect></svg>
          Chop etish (Print)
        </button>
      </div>
    </div>
  </div>
{/if}

<style>
  .dashboard-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
  }

  .dashboard-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 24px;
    margin-bottom: 30px;
  }

  .hospital-name {
    font-size: 0.85rem;
    text-transform: uppercase;
    font-weight: 600;
    color: var(--accent-cyan);
    letter-spacing: 0.5px;
  }

  .doctor-meta {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 4px;
  }

  .doctor-badge {
    background: rgba(59, 130, 246, 0.15);
    color: var(--accent-blue);
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.75rem;
    font-weight: 700;
  }

  .doctor-meta h3 {
    font-size: 1.25rem;
    font-weight: 600;
  }

  .doctor-meta .specialty {
    font-size: 0.95rem;
    color: var(--text-secondary);
  }

  .header-actions {
    display: flex;
    gap: 12px;
  }

  .list-section {
    padding: 30px;
  }

  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
    border-bottom: 1px solid var(--border-light);
    padding-bottom: 16px;
  }

  .count-badge {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--border-light);
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--text-secondary);
  }

  .patient-name-cell {
    font-weight: 600;
    color: var(--text-primary);
  }

  .diagnosis-text {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border-light);
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 0.85rem;
  }

  .btn-sm {
    padding: 6px 12px;
    font-size: 0.8rem;
    gap: 4px;
  }

  .empty-state {
    text-align: center;
    padding: 60px 20px;
    color: var(--text-secondary);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 16px;
  }

  .empty-state p {
    font-size: 1rem;
  }

  .loader-wrapper {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 40px;
    color: var(--text-secondary);
  }

  .spinner {
    width: 20px;
    height: 20px;
    border: 2px solid transparent;
    border-top-color: var(--accent-cyan);
    border-radius: 50%;
    display: inline-block;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to { transform: rotate(360deg); }
  }

  /* Modal styling */
  .modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.7);
    backdrop-filter: blur(8px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    padding: 20px;
    overflow-y: auto;
  }

  .modal-content {
    width: 100%;
    max-width: 600px;
    padding: 30px;
    max-height: 90vh;
    overflow-y: auto;
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
    border-bottom: 1px solid var(--border-light);
    padding-bottom: 12px;
  }

  .close-btn {
    background: none;
    border: none;
    font-size: 2rem;
    color: var(--text-secondary);
    cursor: pointer;
  }

  .close-btn:hover {
    color: var(--text-primary);
  }

  .text-area {
    min-height: 80px;
    resize: vertical;
  }

  .modal-footer {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
    margin-top: 24px;
    border-top: 1px solid var(--border-light);
    padding-top: 20px;
  }

  /* Certificate Paper Layout */
  .cert-view-modal {
    max-width: 680px;
  }

  .certificate-paper {
    background: #ffffff;
    color: #0f172a;
    padding: 40px;
    border-radius: 12px;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
    position: relative;
    overflow: hidden;
    font-family: 'Outfit', sans-serif;
  }

  .cert-watermark {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%) rotate(-30deg);
    font-size: 4rem;
    font-weight: 800;
    color: rgba(16, 185, 129, 0.07);
    white-space: nowrap;
    pointer-events: none;
    user-select: none;
    letter-spacing: 5px;
    border: 8px solid rgba(16, 185, 129, 0.07);
    padding: 10px 30px;
    border-radius: 16px;
  }

  .cert-header {
    display: flex;
    align-items: center;
    gap: 20px;
  }

  .cert-coat {
    color: #0284c7;
    background: #f0f9ff;
    padding: 10px;
    border-radius: 50%;
    border: 2px solid #bae6fd;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .cert-title-block h3 {
    font-size: 0.95rem;
    font-weight: 800;
    color: #1e3a8a;
    letter-spacing: 0.5px;
  }

  .cert-title-block h4 {
    font-size: 0.85rem;
    font-weight: 600;
    color: #475569;
    margin-top: 4px;
  }

  .cert-divider {
    height: 4px;
    background: linear-gradient(90deg, #1e3a8a 0%, #0284c7 50%, #1e3a8a 100%);
    margin: 20px 0;
    border-radius: 2px;
  }

  .cert-main-title {
    text-align: center;
    font-size: 1.5rem;
    font-weight: 800;
    color: #1e3a8a;
    margin-bottom: 5px;
    letter-spacing: 1px;
  }

  .cert-id-tag {
    text-align: center;
    font-size: 0.8rem;
    color: #64748b;
    margin-bottom: 30px;
  }

  .cert-id-tag span {
    font-family: monospace;
    font-weight: 600;
    color: #0f172a;
  }

  .cert-body {
    display: flex;
    flex-direction: column;
    gap: 16px;
    margin-bottom: 40px;
  }

  .info-row {
    display: grid;
    grid-template-columns: 200px 1fr;
    align-items: start;
    border-bottom: 1px dashed #e2e8f0;
    padding-bottom: 10px;
  }

  .info-label {
    font-weight: 600;
    color: #475569;
    font-size: 0.9rem;
  }

  .info-value {
    font-size: 0.95rem;
    color: #0f172a;
    font-weight: 500;
  }

  .info-value.highlight {
    font-weight: 700;
    font-size: 1rem;
    color: #1e3a8a;
  }

  .note-value {
    font-style: italic;
    color: #475569;
  }

  .mt-4 {
    margin-top: 16px;
  }

  .cert-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-top: 20px;
  }

  .signatures {
    display: flex;
    flex-direction: column;
    gap: 20px;
  }

  .signature-line {
    width: 180px;
  }

  .signature-line .line {
    height: 1px;
    background: #475569;
    margin-top: 25px;
  }

  .sign-title {
    font-size: 0.75rem;
    color: #64748b;
    font-weight: 600;
  }

  .seal-placeholder {
    width: 60px;
    height: 60px;
    border: 2px dashed #94a3b8;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #94a3b8;
    margin-top: 10px;
  }

  .qr-block {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
  }

  .qr-image {
    width: 110px;
    height: 110px;
    border: 1px solid #e2e8f0;
    padding: 4px;
    background: white;
    border-radius: 8px;
  }

  .qr-tip {
    font-size: 0.65rem;
    color: #64748b;
    font-weight: 500;
    max-width: 120px;
    text-align: center;
    line-height: 1.2;
  }

  /* Print Styles override */
  @media print {
    /* Hide layout navigation, headers, forms, list sections, and action buttons */
    nav, 
    .dashboard-header, 
    .list-section, 
    .no-print, 
    .modal-header, 
    .modal-footer {
      display: none !important;
    }
    
    /* Make the app wrapper and main content container have no padding/margin and transparent background */
    body, html, .app-wrapper, .main-content {
      background: #ffffff !important;
      color: #000000 !important;
      margin: 0 !important;
      padding: 0 !important;
      box-shadow: none !important;
    }

    /* Reset the modal backdrop positioning and styling for clean paper print */
    .modal-backdrop {
      position: absolute !important;
      left: 0 !important;
      top: 0 !important;
      width: 100% !important;
      height: 100% !important;
      background: #ffffff !important;
      backdrop-filter: none !important;
      -webkit-backdrop-filter: none !important;
      padding: 0 !important;
      display: block !important;
      z-index: 9999 !important;
    }

    .cert-view-modal {
      width: 100% !important;
      max-width: 100% !important;
      background: #ffffff !important;
      border: none !important;
      box-shadow: none !important;
      padding: 0 !important;
      margin: 0 !important;
    }

    .certificate-paper {
      width: 100% !important;
      max-width: 100% !important;
      border: 1px solid #000000 !important;
      border-radius: 0 !important;
      box-shadow: none !important;
      padding: 30px !important;
      color: #000000 !important;
      background: #ffffff !important;
    }

    /* Adjust watermark and text colors for print readability */
    .cert-watermark {
      color: rgba(0, 0, 0, 0.05) !important;
      border-color: rgba(0, 0, 0, 0.05) !important;
    }

    .cert-title-block h3, .cert-main-title, .info-value.highlight {
      color: #000000 !important;
    }
    
    .cert-title-block h4 {
      color: #475569 !important;
    }
  }
</style>
