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
    color: 'var(--olive)',
    // Briefcase / office desk icon
    svgPaths: [
      'M20 7H4a2 2 0 00-2 2v10a2 2 0 002 2h16a2 2 0 002-2V9a2 2 0 00-2-2z',
      'M16 3H8a2 2 0 00-2 2v2h12V5a2 2 0 00-2-2z'
    ]
  },
  {
    key: 'akkul',
    label: 'AKKUL',
    fullName: 'Akuntansi & Keuangan Lembaga',
    file: 'akkul.json',
    color: 'var(--gold)',
    // Calculator icon
    svgPaths: [
      'M9 7H6a2 2 0 00-2 2v9a2 2 0 002 2h12a2 2 0 002-2V9a2 2 0 00-2-2h-3',
      'M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2H9z',
      'M9 14h.01M12 14h.01M15 14h.01M9 17h.01M12 17h.01M15 17h.01M9 11h6'
    ]
  },
  {
    key: 'ps',
    label: 'PS',
    fullName: 'Pemasaran',
    file: 'ps.json',
    color: 'var(--red-accent)',
    // Megaphone/marketing icon
    svgPaths: [
      'M11 5.882V19.24a1.76 1.76 0 01-3.417.592l-2.147-6.15M18 13a3 3 0 100-6M5.436 13.683A4.001 4.001 0 017 6h1.832c4.1 0 7.625-1.234 9.168-3v14c-1.543-1.766-5.067-3-9.168-3H7a3.988 3.988 0 01-1.564-.317z'
    ]
  },
  {
    key: 'tjkt',
    label: 'TJKT',
    fullName: 'Teknik Jaringan Komputer & Telekomunikasi',
    file: 'tjkt.json',
    color: 'var(--black)',
    // Server/network icon
    svgPaths: [
      'M5 12h14M5 12a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v4a2 2 0 01-2 2M5 12a2 2 0 00-2 2v4a2 2 0 002 2h14a2 2 0 002-2v-4a2 2 0 00-2-2',
      'M12 8h.01M12 16h.01'
    ]
  },
  {
    key: 'pplg',
    label: 'PPLG',
    fullName: 'Pengembangan Perangkat Lunak & Gim',
    file: 'pplg.json',
    color: 'var(--olive-dark)',
    // Code brackets icon
    svgPaths: [
      'M8 9l3 3-3 3m5 0h3M5 20h14a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z'
    ]
  }
]

const activeJurusan = computed(() => JURUSAN_LIST.find(j => j.key === selectedJurusan.value))

// ================================================================
// SEARCH LOGIC
// ================================================================
const hasSearched   = computed(() => searchQuery.value.trim().length > 0)
const filteredSiswa = computed(() => {
  if (!hasSearched.value) return siswaData.value
  const q = searchQuery.value.toLowerCase()
  return siswaData.value.filter(s => {
    const nama = String(s.nama || '').toLowerCase()
    return nama.includes(q)
  })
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
            NAWASENA PANCABANA &bull; MPLS 2026 &bull; SMKN 1 CIANJUR &bull;
            NAWASENA PANCABANA &bull; MPLS 2026 &bull; SMKN 1 CIANJUR &bull;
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
              <div class="jurusan-card-icon" :style="{ background: j.color }">
                <svg width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
                  <path v-for="(p, i) in j.svgPaths" :key="i" :d="p" />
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
      <div v-else-if="currentStep === 'search'" key="search" class="search-page">

        <!-- Sticky Search Header -->
        <div class="search-page-topbar">
          <div class="search-topbar-inner">

            <!-- Jurusan branding strip -->
            <div class="search-jurusan-brand">
              <button class="btn-back" @click="kembali">
                <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M19 12H5M12 19l-7-7 7-7"/>
                </svg>
                KEMBALI
              </button>

              <div class="search-jurusan-info">
                <div class="search-jurusan-label">{{ activeJurusan?.label }}</div>
                <div class="search-jurusan-sub">{{ activeJurusan?.fullName }}</div>
              </div>
            </div>

            <!-- Search Input -->
            <div class="search-wrapper">
              <svg class="search-icon-left" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
              </svg>
              <input
                v-model="searchQuery"
                type="text"
                class="search-input"
                placeholder="Ketik nama siswa..."
                autofocus
              />
              <button v-if="searchQuery" class="search-clear" @click="searchQuery = ''" title="Hapus pencarian">
                <svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M18 6L6 18M6 6l12 12"/>
                </svg>
              </button>
            </div>

            <!-- Meta bar: berubah konteksnya saat mencari vs tidak mencari -->
            <div v-if="!isLoading && !fetchError" class="result-meta-bar">
              <template v-if="hasSearched">
                <span class="result-meta-text">
                  <svg width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" style="display:inline-block;vertical-align:middle;margin-right:4px;">
                    <path d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
                  </svg>
                  HASIL UNTUK "{{ searchQuery }}"
                </span>
                <span class="result-meta-count">{{ filteredSiswa.length }} DITEMUKAN</span>
              </template>
              <template v-else>
                <span class="result-meta-text">DAFTAR SISWA JURUSAN</span>
                <span class="result-meta-count">{{ siswaData.length }} SISWA</span>
              </template>
            </div>
          </div>
        </div>

        <!-- Results Area -->
        <div class="search-results-area">

          <!-- Loading -->
          <div v-if="isLoading" class="state-box">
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
              v-for="(siswa, index) in filteredSiswa"
              :key="siswa.id"
              class="student-card"
              @click="bukaModal(siswa)"
            >
              <div class="student-rank">{{ index + 1 }}</div>
              <div class="student-avatar">{{ String(siswa.nama || '?').charAt(0).toUpperCase() }}</div>
              <div class="student-info">
                <div class="student-name">{{ siswa.nama }}</div>
                <div class="student-group">
                  <span class="student-id-tag">{{ siswa.id }}</span>
                  <span>&bull;</span>
                  <span style="text-transform: capitalize;">{{ siswa.kelompok }}</span>
                </div>
              </div>
              <div class="student-arrow-right">
                <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                  <path d="M9 18l6-6-6-6"/>
                </svg>
              </div>
            </button>
          </div>

          <!-- Empty State (hanya muncul saat ada query tapi tidak ada hasil) -->
          <div v-else-if="hasSearched" class="state-box">
            <div class="state-icon">
              <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" width="52" height="52">
                <path d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </div>
            <div class="state-title">TIDAK DITEMUKAN</div>
            <div class="state-desc">Tidak ada siswa dengan nama "{{ searchQuery }}".<br>Coba gunakan ejaan yang berbeda.</div>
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
        <span class="footer-gold">NAWASENA PANCABANA</span>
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
