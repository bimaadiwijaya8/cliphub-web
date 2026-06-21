@extends('layouts.kreator')

@section('title', $campaign['title'] . ' | ClipHub')

@section('content')
<div class="max-w-7xl mx-auto pb-12 relative">

    {{-- TOP NAVIGATION HEADER --}}
    <div class="flex items-center justify-between mb-6 relative z-20">
        <a href="{{ route('kreator.campaigns') }}" class="flex items-center gap-3 w-fit px-4 h-12 rounded-xl bg-neutral-900/80 backdrop-blur-md border border-neutral-800 text-slate-300 hover:text-white hover:bg-neutral-800 transition shadow-lg">
            <i data-lucide="arrow-left" class="w-5 h-5"></i>
            <span class="font-bold text-sm">Kembali</span>
        </a>
        <button class="w-12 h-12 rounded-xl bg-neutral-900/80 backdrop-blur-md border border-neutral-800 flex items-center justify-center text-slate-400 hover:text-white hover:bg-neutral-800 transition shadow-lg">
            <i data-lucide="share-2" class="w-5 h-5"></i>
        </button>
    </div>

    {{-- COVER BANNER --}}
    <div class="w-full h-[280px] md:h-[350px] bg-[#0a0a0a] bg-center bg-cover relative rounded-[1.5rem] overflow-hidden -mb-[5rem] border border-white/5 shadow-2xl" style="background-image: url('{{ asset($campaign['cover']) }}');">
        <div class="absolute inset-0 bg-gradient-to-t from-[#121212] via-[#121212]/30 to-transparent"></div>
    </div>

    {{-- CONTENT WRAPPER --}}
    <div class="relative z-10 px-0 md:px-8">

        {{-- HEAD INFO --}}
        <div class="bg-[#121212] border border-white/10 rounded-[1.5rem] shadow-[0_10px_40px_rgba(0,0,0,0.5)] p-6 md:p-8 mb-8 backdrop-blur-xl relative top-0 mx-4 md:mx-0">
            <div class="flex flex-col lg:flex-row gap-6 items-start lg:items-center justify-between">
                <div class="flex items-center gap-5">
                    <div class="w-16 h-16 rounded-2xl flex items-center justify-center text-2xl font-black text-white shadow-xl shrink-0" style="background: {{ $campaign['dotColor'] }}">
                        {{ $campaign['initial'] }}
                    </div>
                    <div>
                        <h2 class="text-2xl md:text-3xl font-black text-white leading-tight mb-2">{{ $campaign['title'] }}</h2>
                        <div class="flex flex-wrap items-center gap-3">
                            <span class="text-sm font-bold text-slate-300 flex items-center gap-1.5">
                                <i data-lucide="building-2" class="w-4 h-4 text-slate-500"></i>
                                {{ $campaign['brand'] }}
                            </span>
                            <span class="w-1 h-1 rounded-full bg-slate-600 hidden md:block"></span>
                            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-md text-[0.7rem] font-extrabold uppercase tracking-wider bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
                                <i data-lucide="{{ $campaign['type'] == 'clip' ? 'scissors' : 'video' }}" class="w-3.5 h-3.5"></i>
                                {{ strtoupper($campaign['type']) }}
                            </span>
                            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-md text-[0.7rem] font-extrabold uppercase tracking-wider bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                                <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span> TERSEDIA
                            </span>
                        </div>
                    </div>
                </div>

                <div class="text-left lg:text-right bg-neutral-900/50 p-4 rounded-xl border border-white/5 shrink-0 w-full lg:w-auto">
                    <p class="text-[0.7rem] font-bold text-slate-400 uppercase tracking-widest mb-1.5">Tarif Komisi</p>
                    <p class="text-2xl font-black text-emerald-400 flex items-baseline gap-1 lg:justify-end">
                        {{ $campaign['rate'] }} <span class="text-sm text-slate-500 font-bold">/ 1K Tayangan</span>
                    </p>
                </div>
            </div>
        </div>

        {{-- MAIN GRID --}}
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8 items-start px-4 md:px-0">

            {{-- LEFT COLUMN --}}
            <div class="lg:col-span-2 space-y-6">

                {{-- Tugas & Cara Kerja --}}
                <div class="bg-[#121212] border border-white/5 rounded-[1.5rem] p-6 md:p-8 shadow-lg">
                    <h3 class="text-lg font-black text-white flex items-center gap-3 mb-6">
                        <div class="w-8 h-8 rounded-lg bg-emerald-500/20 flex items-center justify-center text-emerald-400">
                            <i data-lucide="briefcase" class="w-4 h-4"></i>
                        </div>
                        Tugas & Cara Kerja
                    </h3>
                    <p class="text-slate-300 text-sm leading-relaxed mb-6">{{ $campaign['desc'] }}</p>
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div class="bg-neutral-900/50 p-4 rounded-xl border border-white/5 flex items-center gap-4">
                            <div class="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center shrink-0">
                                <i data-lucide="youtube" class="w-5 h-5 text-slate-300"></i>
                            </div>
                            <div>
                                <p class="text-[0.65rem] font-bold text-slate-500 uppercase tracking-wide mb-0.5">Unggah Ke</p>
                                <p class="font-bold text-sm text-white">Tiktok & Web</p>
                            </div>
                        </div>
                        <div class="bg-neutral-900/50 p-4 rounded-xl border border-white/5 flex items-center gap-4">
                            <div class="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center shrink-0">
                                <i data-lucide="clock" class="w-5 h-5 text-slate-300"></i>
                            </div>
                            <div>
                                <p class="text-[0.65rem] font-bold text-slate-500 uppercase tracking-wide mb-0.5">Panjang Video</p>
                                <p class="font-bold text-sm text-white">20-60 detik</p>
                            </div>
                        </div>
                    </div>
                </div>

                {{-- Full Brief --}}
                <div class="bg-[#121212] border border-white/5 rounded-[1.5rem] p-6 md:p-8 shadow-lg">
                    <h3 class="text-lg font-black text-white flex items-center gap-3 mb-6">
                        <div class="w-8 h-8 rounded-lg bg-emerald-500/20 flex items-center justify-center text-emerald-400">
                            <i data-lucide="file-text" class="w-4 h-4"></i>
                        </div>
                        Isi Konten Harus Begini
                    </h3>
                    <div class="text-slate-300 text-sm leading-relaxed whitespace-pre-line bg-neutral-900/40 p-5 rounded-xl border border-white/5">{{ $campaign['full_brief'] }}</div>
                    <div class="mt-6 p-5 rounded-xl bg-emerald-900/10 border border-emerald-500/20 flex flex-col sm:flex-row sm:items-center gap-4">
                        <div class="w-12 h-12 rounded-xl bg-emerald-500/20 flex items-center justify-center shrink-0 hidden sm:flex">
                            <i data-lucide="folder-open" class="w-6 h-6 text-emerald-400"></i>
                        </div>
                        <div class="flex-grow">
                            <h4 class="text-white font-bold text-sm">Ambil Bahan Di Sini</h4>
                            <p class="text-xs text-slate-400 mt-0.5">Folder Google Drive (Video & Naskah)</p>
                        </div>
                        <a href="#" class="shrink-0 bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold px-5 py-3 rounded-xl transition-colors flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/20">
                            Buka Tautan <i data-lucide="external-link" class="w-3.5 h-3.5"></i>
                        </a>
                    </div>
                </div>

                {{-- Don'ts --}}
                <div class="bg-red-950/20 border border-red-500/20 rounded-[1.5rem] p-6 md:p-8 shadow-lg">
                    <h3 class="text-lg font-black text-white flex items-center gap-3 mb-4">
                        <div class="w-8 h-8 rounded-lg bg-red-500/20 flex items-center justify-center text-red-500">
                            <i data-lucide="alert-octagon" class="w-4 h-4"></i>
                        </div>
                        JANGAN Lakukan Ini!
                    </h3>
                    <p class="text-xs text-red-400/80 font-medium mb-6 bg-red-500/10 inline-block px-3 py-1.5 rounded-md border border-red-500/10">Awas! Kalau melanggar, konten kamu bisa otomatis ditolak berujung penalti.</p>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-x-6 gap-y-4">
                        <div class="flex items-start gap-3">
                            <div class="mt-0.5 w-5 h-5 rounded-full bg-red-500/20 text-red-500 flex items-center justify-center shrink-0"><i data-lucide="x" class="w-3 h-3"></i></div>
                            <span class="text-slate-300 text-sm leading-snug">Klaim berlebihan atau terlalu hiperbola</span>
                        </div>
                        <div class="flex items-start gap-3">
                            <div class="mt-0.5 w-5 h-5 rounded-full bg-red-500/20 text-red-500 flex items-center justify-center shrink-0"><i data-lucide="x" class="w-3 h-3"></i></div>
                            <span class="text-slate-300 text-sm leading-snug">Menyebut pesaing / brand kompetitor lain</span>
                        </div>
                        <div class="flex items-start gap-3">
                            <div class="mt-0.5 w-5 h-5 rounded-full bg-red-500/20 text-red-500 flex items-center justify-center shrink-0"><i data-lucide="x" class="w-3 h-3"></i></div>
                            <span class="text-slate-300 text-sm leading-snug">Menyebut nominal harga palsu</span>
                        </div>
                        <div class="flex items-start gap-3">
                            <div class="mt-0.5 w-5 h-5 rounded-full bg-red-500/20 text-red-500 flex items-center justify-center shrink-0"><i data-lucide="x" class="w-3 h-3"></i></div>
                            <span class="text-slate-300 text-sm leading-snug">SARA, politik kebencian, & info palsu</span>
                        </div>
                    </div>
                </div>

            </div>

            {{-- RIGHT COLUMN: SIDEBAR --}}
            <div class="lg:col-span-1 border border-white/5 bg-[#121212] p-6 lg:p-8 rounded-[1.5rem] lg:sticky lg:top-8 space-y-8 shadow-lg">

                {{-- Info Detail --}}
                <div>
                    <h3 class="text-md font-black text-white flex items-center gap-2 mb-6">
                        <i data-lucide="info" class="w-4 h-4 text-emerald-500"></i> Info & Status
                    </h3>
                    <div class="space-y-6">
                        <div class="flex flex-col gap-1.5">
                            <p class="text-[0.65rem] font-bold text-slate-500 uppercase tracking-widest">Sistem Pembayaran</p>
                            <p class="text-sm font-semibold text-slate-200">Tayangan otomatis berhenti jika batas waktu tiba.</p>
                        </div>
                        <div class="flex flex-col gap-1.5">
                            <p class="text-[0.65rem] font-bold text-slate-500 uppercase tracking-widest">Batas Waktu</p>
                            <div class="flex items-center gap-2 text-sm font-semibold text-slate-200 bg-neutral-900/50 w-fit px-3 py-1.5 rounded-lg border border-white/5">
                                <i data-lucide="calendar" class="w-4 h-4 text-emerald-400"></i>
                                {{ $campaign['deadline'] }}
                            </div>
                        </div>
                        <div class="flex flex-col gap-1.5">
                            <p class="text-[0.65rem] font-bold text-slate-500 uppercase tracking-widest">Kapasitas Pembuat Konten</p>
                            <div class="flex items-center gap-2 text-sm font-bold {{ $campaign['remaining_slots'] <= 3 ? 'text-red-400' : 'text-amber-400' }}">
                                <i data-lucide="users" class="w-4 h-4"></i>
                                @if($campaign['remaining_slots'] == 0)
                                    Kuota Penuh (0 Sisa)
                                @else
                                    Banyak Peminat (Sisa {{ $campaign['remaining_slots'] }} Kuota)
                                @endif
                            </div>
                            <div class="w-full h-1.5 bg-neutral-800 rounded-full mt-1.5 overflow-hidden">
                                @php
                                    $percentage = $campaign['max_slots'] > 0 ? min(100, ($campaign['participants_count'] / $campaign['max_slots']) * 100) : 0;
                                @endphp
                                <div class="h-full {{ $campaign['remaining_slots'] <= 3 ? 'bg-red-400' : 'bg-amber-400' }} rounded-full" style="width: {{ $percentage }}%;"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <hr class="border-neutral-800">

                {{-- TOMBOL GABUNG KAMPANYE --}}
                <div class="space-y-3" id="join-section">
                    <div class="text-center md:text-left lg:text-center">
                        <p class="text-sm text-slate-200 font-bold mb-1">Siap untuk mulai?</p>
                        <p class="text-[0.7rem] text-slate-500">Pastikan kamu sudah membaca seluruh syarat.</p>
                    </div>

                    @if($campaign['is_joined'])
                        {{-- Sudah bergabung (status dari database) --}}
                        <div class="w-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 font-black py-4 px-6 rounded-[1rem] flex justify-center items-center gap-2">
                            <i data-lucide="check-circle" class="w-5 h-5"></i> Sudah Bergabung
                        </div>
                        <a href="{{ route('kreator.submissions.create') }}" class="w-full bg-blue-600 hover:bg-blue-500 text-white font-black py-3 px-6 rounded-[1rem] transition-all flex justify-center items-center gap-2 text-sm">
                            <i data-lucide="send" class="w-4 h-4"></i> Klaim Tayangan Sekarang
                        </a>
                    @else
                        {{-- Belum bergabung --}}
                        <button id="btn-join"
                            onclick="joinCampaign({{ $campaign['id'] }})"
                            class="w-full bg-emerald-600 hover:bg-emerald-500 text-white font-black py-4 px-6 rounded-[1rem] transition-all shadow-[0_0_20px_rgba(16,185,129,0.3)] hover:shadow-[0_0_30px_rgba(16,185,129,0.5)] hover:-translate-y-0.5 flex justify-center items-center gap-2 group">
                            Gabung Kampanye
                            <i data-lucide="arrow-right" class="w-4 h-4 group-hover:translate-x-1 transition-transform"></i>
                        </button>
                    @endif

                    {{-- Toast --}}
                    <div id="join-toast" class="hidden text-center text-xs font-semibold py-2 px-4 rounded-xl"></div>
                </div>
            </div>

        </div>
    </div>
</div>

<script>
function joinCampaign(campaignId) {
    const btn = document.getElementById('btn-join');
    const toast = document.getElementById('join-toast');

    btn.disabled = true;
    btn.innerHTML = '<svg class="animate-spin w-4 h-4 mr-2" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path></svg> Memproses...';

    fetch(`/kreator/campaigns/${campaignId}/join`, {
        method: 'POST',
        headers: {
            'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content,
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        },
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            document.getElementById('join-section').innerHTML = `
                <div class="text-center md:text-left lg:text-center">
                    <p class="text-sm text-slate-200 font-bold mb-1">Siap untuk mulai?</p>
                    <p class="text-[0.7rem] text-slate-500">Pastikan kamu sudah membaca seluruh syarat.</p>
                </div>
                <div class="w-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 font-black py-4 px-6 rounded-[1rem] flex justify-center items-center gap-2">
                    <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                    Sudah Bergabung
                </div>
                <a href="/kreator/submissions/create" class="w-full bg-blue-600 hover:bg-blue-500 text-white font-black py-3 px-6 rounded-[1rem] transition-all flex justify-center items-center gap-2 text-sm">
                    <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
                    Klaim Tayangan Sekarang
                </a>
                <div class="text-center text-xs font-semibold py-2 px-4 rounded-xl bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">✓ ${data.message}</div>
            `;
            if (window.lucide) window.lucide.createIcons();
        } else {
            btn.disabled = false;
            btn.innerHTML = 'Gabung Kampanye <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>';
            toast.className = 'text-center text-xs font-semibold py-2 px-4 rounded-xl bg-red-500/10 text-red-400 border border-red-500/20';
            toast.textContent = '✗ ' + data.message;
            toast.classList.remove('hidden');
        }
    })
    .catch(() => {
        btn.disabled = false;
        btn.innerHTML = 'Gabung Kampanye';
        toast.className = 'text-center text-xs font-semibold py-2 px-4 rounded-xl bg-red-500/10 text-red-400 border border-red-500/20';
        toast.textContent = '✗ Terjadi kesalahan. Silakan coba lagi.';
        toast.classList.remove('hidden');
    });
}

document.addEventListener('DOMContentLoaded', () => {
    if (window.lucide) window.lucide.createIcons();
});
</script>
@endsection
