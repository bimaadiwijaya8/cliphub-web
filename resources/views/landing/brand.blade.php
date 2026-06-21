@extends('layouts.landing')

@section('content')
<style>
    .role-landing-hero {
        align-items: flex-start;
        padding-top: 220px;
    }

    @media (max-width: 768px) {
        .role-landing-hero {
            padding-top: 150px;
        }
    }
</style>

<section class="role-landing-hero relative min-h-screen flex overflow-hidden pb-20">
    <div class="absolute inset-0 pointer-events-none">
        <div class="absolute top-0 left-1/2 -translate-x-1/2 -translate-y-1/3 w-[760px] h-[520px] opacity-[0.12]">
            <div class="absolute inset-0 bg-teal-500 rounded-full blur-[140px]"></div>
        </div>
        <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:64px_64px] [mask-image:radial-gradient(ellipse_70%_55%_at_50%_25%,black,transparent)]"></div>
    </div>

    <div class="max-w-6xl mx-auto px-5 sm:px-8 relative z-10">
        <div class="grid lg:grid-cols-[1.05fr_0.95fr] gap-12 items-center">
            <div data-aos="fade-up">
                <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-emerald-500/[0.08] border border-emerald-500/[0.15] mb-7">
                    <i data-lucide="briefcase" class="w-3.5 h-3.5 text-emerald-400"></i>
                    <span class="text-emerald-400 text-xs font-semibold tracking-wide">Untuk Pemilik Merek</span>
                </div>
                <h1 class="text-[clamp(2.4rem,5vw,4.3rem)] font-extrabold tracking-tight leading-[1.08] text-white mb-6">
                    Jalankan Kampanye Konten Buatan Pengguna Berbasis Kinerja.
                </h1>
                <p class="text-base sm:text-lg text-zinc-400 leading-relaxed mb-9 max-w-2xl">
                    Buat kampanye, tentukan anggaran dan RPM, lalu biarkan pembuat konten mendistribusikan konten ke audiens mereka. Anda membayar hanya untuk tayangan valid.
                </p>
                <div class="flex flex-col sm:flex-row gap-3">
                    <a href="/register" class="inline-flex justify-center items-center gap-2 px-8 py-4 rounded-2xl bg-emerald-400 text-black text-[15px] font-bold transition-all duration-300 hover:bg-emerald-300 hover:-translate-y-0.5 shadow-[0_0_30px_rgba(52,211,153,0.2)]">
                        Daftar Sebagai Pemilik Merek <i data-lucide="arrow-right" class="w-4 h-4"></i>
                    </a>
                    <a href="/login" class="inline-flex justify-center items-center gap-2 px-8 py-4 rounded-2xl text-[15px] font-semibold text-zinc-300 bg-white/[0.04] border border-white/[0.08] hover:bg-white/[0.07] transition-all duration-300">
                        Masuk Dasbor
                    </a>
                </div>
            </div>

            <div data-aos="fade-up" data-aos-delay="120" class="grid gap-4">
                <div class="bg-white/[0.03] border border-white/[0.06] rounded-2xl p-6">
                    <div class="flex items-center gap-3 mb-4">
                        <div class="w-11 h-11 rounded-xl bg-emerald-500/10 flex items-center justify-center">
                            <i data-lucide="target" class="w-5 h-5 text-emerald-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Arahan jelas untuk kreator</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Atur tujuan, materi, ketentuan unggahan, durasi kampanye, dan batas anggaran dari satu tempat.</p>
                </div>
                <div class="bg-white/[0.03] border border-white/[0.06] rounded-2xl p-6">
                    <div class="flex items-center gap-3 mb-4">
                        <div class="w-11 h-11 rounded-xl bg-teal-500/10 flex items-center justify-center">
                            <i data-lucide="shield-check" class="w-5 h-5 text-teal-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Pembayaran aman via rekening bersama</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Dana kampanye tersimpan aman dan disalurkan setelah kiriman serta tayangan lolos verifikasi.</p>
                </div>
                <div class="bg-white/[0.03] border border-white/[0.06] rounded-2xl p-6">
                    <div class="flex items-center gap-3 mb-4">
                        <div class="w-11 h-11 rounded-xl bg-cyan-500/10 flex items-center justify-center">
                            <i data-lucide="activity" class="w-5 h-5 text-cyan-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Pantau kinerja kampanye</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Lihat kiriman, status persetujuan, anggaran terpakai, dan kinerja pembuat konten dari dasbor pemilik merek.</p>
                </div>
            </div>
        </div>
    </div>
</section>
@endsection
