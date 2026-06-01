<script>
  import { onMount } from 'svelte';
  import { navigate } from '../router.js';
  import { API_BASE } from '../config.js';

  let token = null;
  let hospitals = [];
  let doctors = [];
  let isLoading = true;
  let errorMsg = '';
  let successMsg = '';

  // Hospital Form Fields
  let newHospName = '';
  let newHospAddress = '';
  let isHospSubmitting = false;

  // Doctor Form Fields
  let newDocHospitalId = '';
  let newDocName = '';
  let newDocSpecialty = '';
  let newDocUsername = '';
  let newDocPassword = '';
  let isDocSubmitting = false;

  onMount(async () => {
    token = localStorage.getItem('med_token');
    const doctorStr = localStorage.getItem('med_doctor');
    const hospitalStr = localStorage.getItem('med_hospital');

    // Simple role verification: admin token must be 'admin-token'
    if (!token || token !== 'admin-token') {
      navigate('/login');
      return;
    }

    await loadData();
  });

  async function loadData() {
    isLoading = true;
    errorMsg = '';
    try {
      // Load hospitals
      const hospResponse = await fetch(`${API_BASE}/api/admin/hospitals`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (!hospResponse.ok) throw new Error('Shifoxonalarni yuklashda xatolik');
      hospitals = await hospResponse.json();

      // Load doctors
      const docResponse = await fetch(`${API_BASE}/api/admin/doctors`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (!docResponse.ok) throw new Error('Shifokorlarni yuklashda xatolik');
      doctors = await docResponse.json();
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isLoading = false;
    }
  }

  async function handleAddHospital() {
    isHospSubmitting = true;
    errorMsg = '';
    successMsg = '';

    try {
      const response = await fetch(`${API_BASE}/api/admin/hospitals`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          name: newHospName,
          address: newHospAddress
        })
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Shifoxona qo\'shishda xatolik');

      newHospName = '';
      newHospAddress = '';
      successMsg = "Yangi shifoxona muvaffaqiyatli qo'shildi!";
      await loadData();
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isHospSubmitting = false;
    }
  }

  async function handleDeleteHospital(id) {
    if (!confirm("Diqqat! Shifoxonani o'chirsangiz, unga tegishli barcha shifokorlar ham tizimdan o'chiriladi. Rozimisiz?")) {
      return;
    }

    errorMsg = '';
    successMsg = '';

    try {
      const response = await fetch(`${API_BASE}/api/admin/hospitals/${id}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Shifoxonani o\'chirishda xatolik');

      successMsg = "Shifoxona va uning shifokorlari muvaffaqiyatli o'chirildi!";
      await loadData();
    } catch (err) {
      errorMsg = err.message;
    }
  }

  async function handleAddDoctor() {
    isDocSubmitting = true;
    errorMsg = '';
    successMsg = '';

    try {
      const response = await fetch(`${API_BASE}/api/admin/doctors`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          hospital_id: newDocHospitalId,
          name: newDocName,
          specialty: newDocSpecialty,
          username: newDocUsername,
          password: newDocPassword
        })
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Shifokor qo\'shishda xatolik');

      newDocHospitalId = '';
      newDocName = '';
      newDocSpecialty = '';
      newDocUsername = '';
      newDocPassword = '';
      successMsg = "Yangi shifokor muvaffaqiyatli ro'yxatga olindi!";
      await loadData();
    } catch (err) {
      errorMsg = err.message;
    } finally {
      isDocSubmitting = false;
    }
  }

  async function handleDeleteDoctor(id) {
    if (!confirm("Shifokorni tizimdan o'chirishni tasdiqlaysizmi?")) {
      return;
    }

    errorMsg = '';
    successMsg = '';

    try {
      const response = await fetch(`${API_BASE}/api/admin/doctors/${id}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Shifokorni o\'chirishda xatolik');

      successMsg = "Shifokor tizimdan o'chirildi!";
      await loadData();
    } catch (err) {
      errorMsg = err.message;
    }
  }
</script>

<div class="admin-container fade-in">
  <!-- Title Header -->
  <div class="admin-header glass-panel">
    <div>
      <span class="panel-subtitle">TIZIM BOSHQARUVI</span>
      <h1>Administrator Boshqaruv Paneli</h1>
    </div>
    <div class="admin-badge">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
      Admin: Yagona Reyestr
    </div>
  </div>

  {#if errorMsg}
    <div class="error-alert">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
      <span>{errorMsg}</span>
    </div>
  {/if}

  {#if successMsg}
    <div class="success-alert">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
      <span>{successMsg}</span>
    </div>
  {/if}

  {#if isLoading}
    <div class="loader-wrapper glass-panel">
      <span class="spinner"></span> Yuklanmoqda...
    </div>
  {:else}
    <div class="admin-sections-grid">
      <!-- 1. HOSPITAL MANAGEMENT -->
      <div class="management-section glass-panel">
        <div class="section-title-wrapper">
          <h2>🏥 Shifoxonalar ({hospitals.length})</h2>
        </div>

        <!-- Add Hospital Form -->
        <form on:submit|preventDefault={handleAddHospital} class="inline-form">
          <h4>Yangi shifoxona qo'shish</h4>
          <div class="form-group">
            <label class="form-label" for="hosp_name">Shifoxona nomi</label>
            <input 
              type="text" 
              id="hosp_name" 
              class="form-input" 
              placeholder="Masalan: 3-sonli Bolalar Shifoxonasi" 
              bind:value={newHospName}
              required
              disabled={isHospSubmitting}
            />
          </div>
          <div class="form-group">
            <label class="form-label" for="hosp_addr">Manzil</label>
            <input 
              type="text" 
              id="hosp_addr" 
              class="form-input" 
              placeholder="Masalan: Toshkent sh., Mirzo Ulug'bek tumani, 5-uy" 
              bind:value={newHospAddress}
              required
              disabled={isHospSubmitting}
            />
          </div>
          <button type="submit" class="btn btn-primary" disabled={isHospSubmitting}>
            {isHospSubmitting ? 'Qo\'shilmoqda...' : 'Shifoxona qo\'shish'}
          </button>
        </form>

        <div class="divider"></div>

        <!-- Hospitals List -->
        <div class="list-wrapper">
          {#if hospitals.length === 0}
            <p class="empty-text">Shifoxonalar mavjud emas.</p>
          {:else}
            <table class="custom-table admin-table">
              <thead>
                <tr>
                  <th>Nomi</th>
                  <th>Manzili</th>
                  <th>Amal</th>
                </tr>
              </thead>
              <tbody>
                {#each hospitals as hosp}
                  <tr>
                    <td class="bold-text">{hosp.name}</td>
                    <td class="text-muted">{hosp.address}</td>
                    <td>
                      <button class="btn btn-danger-outline btn-xs" on:click={() => handleDeleteHospital(hosp.id)}>
                        O'chirish
                      </button>
                    </td>
                  </tr>
                {/each}
              </tbody>
            </table>
          {/if}
        </div>
      </div>

      <!-- 2. DOCTORS MANAGEMENT -->
      <div class="management-section glass-panel">
        <div class="section-title-wrapper">
          <h2>👨‍⚕️ Shifokorlar ({doctors.length})</h2>
        </div>

        <!-- Add Doctor Form -->
        <form on:submit|preventDefault={handleAddDoctor} class="inline-form">
          <h4>Yangi shifokor ro'yxatga olish</h4>
          
          <div class="form-group">
            <label class="form-label" for="doc_hosp">Biriktirilgan shifoxona</label>
            <select id="doc_hosp" class="form-input select-input" bind:value={newDocHospitalId} required disabled={isDocSubmitting}>
              <option value="" disabled selected>Shifoxonani tanlang</option>
              {#each hospitals as hosp}
                <option value={hosp.id}>{hosp.name}</option>
              {/each}
            </select>
          </div>

          <div class="grid-cols-2">
            <div class="form-group">
              <label class="form-label" for="doc_name">F.I.Sh.</label>
              <input 
                type="text" 
                id="doc_name" 
                class="form-input" 
                placeholder="Dr. Sardor Rahimov" 
                bind:value={newDocName}
                required
                disabled={isDocSubmitting}
              />
            </div>
            <div class="form-group">
              <label class="form-label" for="doc_spec">Mutaxassisligi</label>
              <input 
                type="text" 
                id="doc_spec" 
                class="form-input" 
                placeholder="Terapevt, Kardiolog..." 
                bind:value={newDocSpecialty}
                required
                disabled={isDocSubmitting}
              />
            </div>
          </div>

          <div class="grid-cols-2">
            <div class="form-group">
              <label class="form-label" for="doc_user">Login (Username)</label>
              <input 
                type="text" 
                id="doc_user" 
                class="form-input" 
                placeholder="sardor_r" 
                bind:value={newDocUsername}
                required
                disabled={isDocSubmitting}
              />
            </div>
            <div class="form-group">
              <label class="form-label" for="doc_pass">Parol</label>
              <input 
                type="text" 
                id="doc_pass" 
                class="form-input" 
                placeholder="Parol yozing" 
                bind:value={newDocPassword}
                required
                disabled={isDocSubmitting}
              />
            </div>
          </div>

          <button type="submit" class="btn btn-primary" disabled={isDocSubmitting}>
            {isDocSubmitting ? 'Qo\'shilmoqda...' : 'Shifokor qo\'shish'}
          </button>
        </form>

        <div class="divider"></div>

        <!-- Doctors List -->
        <div class="list-wrapper">
          {#if doctors.length === 0}
            <p class="empty-text">Shifokorlar mavjud emas.</p>
          {:else}
            <table class="custom-table admin-table">
              <thead>
                <tr>
                  <th>F.I.Sh.</th>
                  <th>Kasalxona / Mutaxassislik</th>
                  <th>Login / Parol</th>
                  <th>Amal</th>
                </tr>
              </thead>
              <tbody>
                {#each doctors as doc}
                  <tr>
                    <td class="bold-text">
                      {doc.name}
                      <span class="small-badge">{doc.specialty}</span>
                    </td>
                    <td>
                      <span class="hospital-subtext">{doc.hospital_name}</span>
                    </td>
                    <td>
                      <code class="credentials-tag">U: {doc.username}</code><br/>
                      <code class="credentials-tag">P: {doc.password}</code>
                    </td>
                    <td>
                      <button class="btn btn-danger-outline btn-xs" on:click={() => handleDeleteDoctor(doc.id)}>
                        O'chirish
                      </button>
                    </td>
                  </tr>
                {/each}
              </tbody>
            </table>
          {/if}
        </div>
      </div>
    </div>
  {/if}
</div>

<style>
  .admin-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px 40px 20px;
  }

  .admin-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 24px;
    margin-bottom: 30px;
  }

  .panel-subtitle {
    font-size: 0.85rem;
    text-transform: uppercase;
    font-weight: 700;
    color: var(--accent-cyan);
    letter-spacing: 1px;
  }

  .admin-header h1 {
    font-size: 1.6rem;
    font-weight: 800;
    margin-top: 4px;
  }

  .admin-badge {
    background: rgba(6, 182, 212, 0.15);
    color: var(--accent-cyan);
    padding: 6px 14px;
    border-radius: 9999px;
    font-size: 0.85rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 8px;
    border: 1px solid rgba(6, 182, 212, 0.3);
  }

  .error-alert, .success-alert {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 16px;
    border-radius: 10px;
    margin-bottom: 24px;
    font-size: 0.9rem;
  }

  .error-alert {
    background: rgba(244, 63, 94, 0.1);
    color: var(--accent-rose);
    border: 1px solid rgba(244, 63, 94, 0.2);
  }

  .success-alert {
    background: rgba(16, 185, 129, 0.1);
    color: var(--accent-emerald);
    border: 1px solid rgba(16, 185, 129, 0.2);
  }

  .admin-sections-grid {
    display: grid;
    grid-template-columns: 1fr 1.2fr;
    gap: 30px;
  }

  @media (max-width: 992px) {
    .admin-sections-grid {
      grid-template-columns: 1fr;
    }
  }

  .management-section {
    padding: 24px;
    display: flex;
    flex-direction: column;
  }

  .section-title-wrapper {
    margin-bottom: 20px;
    border-bottom: 1px solid var(--border-light);
    padding-bottom: 12px;
  }

  .section-title-wrapper h2 {
    font-size: 1.25rem;
    font-weight: 700;
  }

  .inline-form {
    background: rgba(15, 23, 42, 0.3);
    border: 1px solid var(--border-light);
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 24px;
  }

  .inline-form h4 {
    font-size: 0.95rem;
    color: var(--text-primary);
    margin-bottom: 16px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .select-input {
    appearance: none;
    background-image: url("data:image/svg+xml;charset=UTF-8,%3csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2394a3b8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3e%3cpolyline points='6 9 12 15 18 9'%3e%3c/polyline%3e%3c/svg%3e");
    background-repeat: no-repeat;
    background-position: right 16px center;
    background-size: 16px;
    padding-right: 40px;
  }

  .divider {
    height: 1px;
    background: var(--border-light);
    margin: 10px 0 20px 0;
  }

  .bold-text {
    font-weight: 600;
    color: var(--text-primary);
  }

  .hospital-subtext {
    font-size: 0.85rem;
    color: var(--text-secondary);
  }

  .small-badge {
    display: inline-block;
    font-size: 0.7rem;
    background: rgba(59, 130, 246, 0.15);
    color: var(--accent-blue);
    padding: 1px 6px;
    border-radius: 4px;
    font-weight: 600;
    margin-left: 6px;
  }

  .credentials-tag {
    font-size: 0.75rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid var(--border-light);
    padding: 2px 6px;
    border-radius: 4px;
    display: inline-block;
    margin-top: 2px;
    font-family: monospace;
    color: var(--accent-cyan);
  }

  .empty-text {
    color: var(--text-secondary);
    font-size: 0.9rem;
    text-align: center;
    padding: 20px;
  }

  .admin-table th, .admin-table td {
    padding: 12px;
    font-size: 0.85rem;
  }

  .btn-danger-outline {
    background: rgba(244, 63, 94, 0.05);
    color: var(--accent-rose);
    border: 1px solid rgba(244, 63, 94, 0.2);
  }

  .btn-danger-outline:hover {
    background: var(--accent-rose);
    color: white;
    border-color: var(--accent-rose);
  }

  .btn-xs {
    padding: 4px 8px;
    font-size: 0.75rem;
  }

  .loader-wrapper {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    padding: 60px;
    color: var(--text-secondary);
  }

  .spinner {
    width: 20px;
    height: 20px;
    border: 2px solid transparent;
    border-top-color: var(--accent-cyan);
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to { transform: rotate(360deg); }
  }
</style>
