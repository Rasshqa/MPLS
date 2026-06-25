<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

// ================================================================
// LOGO CYCLING — berganti setiap 5 detik dengan animasi rotasi kanan
// ================================================================
const logos = ['/image/logo1.png', '/image/logo2.png']
const currentLogoIndex = ref(0)
const currentLogo = computed(() => logos[currentLogoIndex.value])
let logoTimer = null

// ================================================================
// STATE
// ================================================================
const currentStep     = ref('landing')
const selectedJurusan = ref(null)
const siswaData       = ref([])
const selectedSiswa   = ref(null)
const isLoading       = ref(false)
const fetchError      = ref(null)
const searchQuery     = ref('')
const masterKelompok  = ref({})

// ================================================================
// JURUSAN CONFIG
// ================================================================
const JURUSAN_LIST = [
  {
    key: 'mplb',
    label: 'MPLB',
    fullName: 'Manajemen Perkantoran & Layanan Bisnis',
    file: 'mplb.json',
    svgPath: 'M4 21V5a2 2 0 012-2h12a2 2 0 012 2v16M4 21h16M9 21v-4a2 2 0 012-2h2a2 2 0 012 2v4m-8-8h.01M15 13h.01M11 9h.01M15 9h.01'
  },
  {
    key: 'akkul',
    label: 'AKKUL',
    fullName: 'Akuntansi & Keuangan Lembaga',
    file: 'akkul.json',
    svgPath: 'M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z'
  },
  {
    key: 'ps',
    label: 'PS',
    fullName: 'Pemasaran',
    file: 'ps.json',
    svgPath: 'M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z'
  },
  {
    key: 'tjkt',
    label: 'TJKT',
    fullName: 'Teknik Jaringan Komputer & Telekomunikasi',
    file: 'tjkt.json',
    svgPath: 'M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9'
  },
  {
    key: 'pplg',
    label: 'PPLG',
    fullName: 'Pengembangan Perangkat Lunak & Gim',
    file: 'pplg.json',
    svgPath: 'M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4'
  }
]

const activeJurusan = computed(() => JURUSAN_LIST.find(j => j.key === selectedJurusan.value))

// ================================================================
// SEARCH LOGIC
// ================================================================
const filteredSiswa = computed(() => {
  if (!searchQuery.value.trim()) return siswaData.value
  const q = searchQuery.value.toLowerCase()
  return siswaData.value.filter(s =>
    s.nama.toLowerCase().includes(q) ||
    s.id.toLowerCase().includes(q)
  )
})

// ================================================================
// ACTIONS
// ================================================================
async function pilihJurusan(jurusan) {
  selectedJurusan.value = jurusan.key
  isLoading.value       = true
  fetchError.value      = null
  currentStep.value     = 'search'
  searchQuery.value     = ''

  try {
    const res = await fetch(`/data/${jurusan.file}`)
    if (!res.ok) throw new Error(`HTTP Error: ${res.status}`)
    siswaData.value = await res.json()
  } catch (err) {
    fetchError.value = err.message || 'Gagal memuat data jurusan.'
    siswaData.value  = []
  } finally {
    isLoading.value = false
  }
}

// ================================================================
// MASTER KELOMPOK LOOKUP
// ================================================================
const selectedKelompokData = computed(() => {
  if (!selectedSiswa.value || !masterKelompok.value) return null
  const k = selectedSiswa.value.kelompok?.toLowerCase()
  if (!k) return null
  return masterKelompok.value[k] || {
    nama: selectedSiswa.value.kelompok,
    mentor: [],
    link_wa: null
  }
})

function kembali() {
  currentStep.value   = 'landing'
  searchQuery.value   = ''
  selectedSiswa.value = null
  fetchError.value    = null
}

function bukaModal(siswa) { selectedSiswa.value = siswa }
function tutupModal()     { selectedSiswa.value = null }

// ================================================================
// LIFECYCLE
// ================================================================
function handleKeydown(e) { if (e.key === 'Escape' && selectedSiswa.value) tutupModal() }

onMounted(async () => {
  window.addEventListener('keydown', handleKeydown)
  logoTimer = setInterval(() => {
    currentLogoIndex.value = (currentLogoIndex.value + 1) % logos.length
  }, 5000)

  try {
    const res = await fetch('/data/master_kelompok.json')
    if (res.ok) masterKelompok.value = await res.json()
  } catch (err) {
    console.error('Gagal memuat master_kelompok.json', err)
  }
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
  clearInterval(logoTimer)
})
</script>

<template>
  <div class="app-wrapper">

    <!-- ============================================================
         HEADER
         ============================================================ -->
    <header class="site-header">
      <div class="header-inner">
        <div class="header-brand">
          <div class="header-logo">
            <Transition name="logo-spin">
              <img
                :key="currentLogoIndex"
                :src="currentLogo"
                alt="Logo MPLS SMKN 1 Cianjur"
                class="header-logo-img"
              />
            </Transition>
          </div>
          <div>
            <h1 class="header-title-main">SMKN 1 CIANJUR</h1>
            <div class="header-title-sub">MPLS 2026</div>
          </div>
        </div>

        <div class="header-badge">
          <svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>
          </svg>
          PENCARIAN KELOMPOK
        </div>
      </div>
    </header>

    <!-- ============================================================
         LANDING PAGE
         ============================================================ -->
    <Transition name="fade" mode="out-in">
      <div v-if="currentStep === 'landing'" key="landing">

        <!-- Marquee Band -->
        <div class="hero-band">
          <div class="hero-band-text">
            PANCABANA PANCAWALUYA &bull; MPLS 2026 &bull; SMKN 1 CIANJUR &bull;
            PANCABANA PANCAWALUYA &bull; MPLS 2026 &bull; SMKN 1 CIANJUR &bull;
          </div>
        </div>

        <!-- Hero Grid -->
        <main class="main-content">
          <div class="hero-grid">

            <!-- Left: Logo Panel -->
            <div class="hero-wayang-panel">
              <div class="hero-logo-wrapper">
                <Transition name="logo-spin">
                  <img
                    :key="currentLogoIndex"
                    :src="currentLogo"
                    alt="Logo MPLS SMKN 1 Cianjur"
                    class="hero-logo-img"
                  />
                </Transition>
              </div>
            </div>

            <!-- Right: Hero Text -->
            <div class="hero-text-panel">
              <div class="hero-eyebrow">
                <div class="hero-eyebrow-line"></div>
                <span class="text-label" style="color: var(--olive);">SISTEM INFORMASI KELOMPOK</span>
              </div>

              <div class="hero-headline-box">
                <h2 class="text-display-lg">TEMUKAN KELOMPOK</h2>
                <h2 class="text-display-xl" style="color: var(--cream); -webkit-text-stroke: 1.5px var(--black);">MPLS 2026</h2>
              </div>

              <p class="hero-desc">
                Selamat datang di portal pencarian kelompok Masa Pengenalan Lingkungan Sekolah
                SMKN 1 Cianjur. Pilih jurusan Anda untuk melihat informasi kelompok dan mentor pendamping.
              </p>
            </div>
          </div>
        </main>

        <!-- Jurusan Selection -->
        <section class="jurusan-section">
          <div class="jurusan-section-header">
            <span class="jurusan-section-title">PILIH JURUSAN ANDA</span>
            <svg width="20" height="20" fill="none" stroke="var(--cream)" stroke-width="2" viewBox="0 0 24 24">
              <circle cx="6" cy="6" r="3"/><circle cx="18" cy="6" r="3"/>
              <circle cx="6" cy="18" r="3"/><circle cx="18" cy="18" r="3"/>
            </svg>
          </div>

          <div class="jurusan-grid">
            <button
              v-for="j in JURUSAN_LIST"
              :key="j.key"
              class="jurusan-card"
              @click="pilihJurusan(j)"
            >
              <div class="jurusan-card-icon">
                <svg width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="square" viewBox="0 0 24 24">
                  <path :d="j.svgPath" />
                </svg>
              </div>
              <div class="jurusan-card-label">{{ j.label }}</div>
              <div class="jurusan-card-name">{{ j.fullName }}</div>

              <div class="jurusan-card-arrow">
                <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </div>
            </button>
          </div>
        </section>

      </div>


      <!-- ============================================================
           SEARCH PAGE
           ============================================================ -->
      <div v-else-if="currentStep === 'search'" key="search">

        <!-- Search Page Top Bar -->
        <div class="search-page-topbar">
          <div class="search-area">
            <div class="search-page-header">
              <div>
                <button class="btn-back" @click="kembali">
                  <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                    <path d="M19 12H5M12 19l-7-7 7-7"/>
                  </svg>
                  KEMBALI
                </button>
              </div>
              <div style="text-align: right;">
                <div class="search-jurusan-title">{{ activeJurusan?.label }}</div>
                <div class="search-jurusan-sub">{{ activeJurusan?.fullName }}</div>
              </div>
            </div>

            <!-- Search Input -->
            <div class="search-wrapper">
              <svg class="search-icon-left" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
              </svg>
              <input
                v-model="searchQuery"
                type="text"
                class="search-input"
                placeholder="Ketik nama atau ID pendaftaran..."
                autofocus
              />
              <button v-if="searchQuery" class="search-clear" @click="searchQuery = ''">
                <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M18 6L6 18M6 6l12 12"/>
                </svg>
              </button>
            </div>

            <!-- Result Meta -->
            <div v-if="!isLoading && !fetchError" class="result-meta-bar">
              <span class="result-meta-text">HASIL PENCARIAN</span>
              <span class="result-meta-count">{{ filteredSiswa.length }} SISWA</span>
            </div>
          </div>
        </div>

        <!-- Results Area -->
        <div class="search-area" style="padding-top: 0;">

          <!-- Loading -->
          <div v-if="isLoading" class="state-box" style="padding: 4rem 2rem;">
            <div class="spinner-wrap">
              <div class="spinner"></div>
              <div class="spinner-text">MEMUAT DATA {{ activeJurusan?.label }}...</div>
            </div>
          </div>

          <!-- Error -->
          <div v-else-if="fetchError" class="state-box">
            <div class="state-icon" style="color: var(--red-accent);">
              <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" width="52" height="52">
                <path d="M12 9v4m0 4h.01M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/>
              </svg>
            </div>
            <div class="state-title">GAGAL MEMUAT DATA</div>
            <div class="state-desc">{{ fetchError }}</div>
          </div>

          <!-- Result List -->
          <div v-else-if="filteredSiswa.length > 0" class="result-list">
            <button
              v-for="siswa in filteredSiswa"
              :key="siswa.id"
              class="student-card"
              @click="bukaModal(siswa)"
            >
              <div class="student-avatar">{{ siswa.nama.charAt(0) }}</div>
              <div>
                <div class="student-name">{{ siswa.nama }}</div>
                <div class="student-group">{{ siswa.id }} &bull; {{ siswa.kelompok }}</div>
              </div>
              <div class="student-arrow-right">
                <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M9 18l6-6-6-6"/>
                </svg>
              </div>
            </button>
          </div>

          <!-- Empty State -->
          <div v-else class="state-box">
            <div class="state-icon">
              <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" width="52" height="52">
                <path d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </div>
            <div class="state-title">SISWA TIDAK DITEMUKAN</div>
            <div class="state-desc">Coba gunakan kata kunci atau ejaan yang berbeda.</div>
          </div>

        </div>
      </div>
    </Transition>

    <!-- ============================================================
         FOOTER
         ============================================================ -->
    <footer class="site-footer">
      <div class="footer-inner">
        <span class="footer-text">&copy; 2026 PANITIA MPLS SMKN 1 CIANJUR. ALL RIGHTS RESERVED.</span>
        <span class="footer-gold">PANCABANA PANCAWALUYA</span>
      </div>
    </footer>

    <!-- ============================================================
         MODAL DETAIL
         ============================================================ -->
    <Transition name="fade">
      <div v-if="selectedSiswa" class="modal-backdrop" @click.self="tutupModal">
        <div class="modal-card">

          <div class="modal-header">
            <div>
              <div class="modal-eyebrow">DETAIL DATA SISWA</div>
              <div class="modal-student-name">{{ selectedSiswa.nama }}</div>
            </div>
            <button class="modal-close-btn" @click="tutupModal">
              <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="3" viewBox="0 0 24 24">
                <path d="M18 6L6 18M6 6l12 12"/>
              </svg>
            </button>
          </div>

          <div class="modal-body">

            <!-- Info Grid -->
            <div class="modal-info-grid">
              <div class="modal-info-cell">
                <div class="modal-info-label">JURUSAN</div>
                <div class="modal-info-value">{{ activeJurusan?.label }}</div>
              </div>
              <div class="modal-info-cell accent">
                <div class="modal-info-label">NAMA KELOMPOK</div>
                <div class="modal-info-value">{{ selectedKelompokData?.nama || selectedSiswa.kelompok }}</div>
              </div>
            </div>

            <!-- Mentor Box -->
            <div class="mentor-box">
              <div class="mentor-box-header">
                <svg width="14" height="14" fill="none" stroke="var(--cream)" stroke-width="2" viewBox="0 0 24 24">
                  <path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2M9 11a4 4 0 100-8 4 4 0 000 8zm7.5 4a3.5 3.5 0 100-7 3.5 3.5 0 000 7z"/>
                </svg>
                <span class="mentor-box-title">MENTOR PENDAMPING</span>
              </div>

              <div v-if="selectedKelompokData?.mentor?.length" class="mentor-photo-row">
                <div
                  v-for="(mentor, idx) in selectedKelompokData.mentor"
                  :key="idx"
                  class="mentor-photo-item"
                >
                  <img :src="mentor.foto" :alt="mentor.nama" class="mentor-photo-img" />
                  <span class="mentor-photo-name">{{ mentor.nama }}</span>
                </div>
              </div>
              <div v-else class="mentor-item">
                <div class="mentor-name-text" style="color: var(--olive-dark); font-style: italic;">
                  Data mentor belum tersedia.
                </div>
              </div>
            </div>

            <div class="brutalist-divider"></div>

            <!-- WhatsApp Button -->
            <template v-if="selectedKelompokData?.link_wa">
              <a
                :href="selectedKelompokData.link_wa"
                target="_blank"
                rel="noopener noreferrer"
                class="btn-wa"
              >
                <svg width="22" height="22" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>
                </svg>
                GABUNG GRUP WHATSAPP
              </a>
              <div class="wa-note">TAP TOMBOL DI ATAS UNTUK MEMBUKA TAUTAN GRUP</div>
            </template>

          </div>
        </div>
      </div>
    </Transition>

  </div>
</template>
