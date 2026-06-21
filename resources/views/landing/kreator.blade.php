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
            <div class="absolute inset-0 bg-emerald-500 rounded-full blur-[140px]"></div>
        </div>
        <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:64px_64px] [mask-image:radial-gradient(ellipse_70%_55%_at_50%_25%,black,transparent)]"></div>
    </div>

    <div class="max-w-6xl mx-auto px-5 sm:px-8 relative z-10">
        <div class="grid lg:grid-cols-[1.05fr_0.95fr] gap-12 items-center">
            <div data-aos="fade-up">
                <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-emerald-500/[0.08] border border-emerald-500/[0.15] mb-7">
                    <i data-lucide="sparkles" class="w-3.5 h-3.5 text-emerald-400"></i>
                    <span class="text-emerald-400 text-xs font-semibold tracking-wide">Untuk Pembuat Konten & Pembuat Klip</span>
                </div>
                <h1 class="text-[clamp(2.4rem,5vw,4.3rem)] font-extrabold tracking-tight leading-[1.08] text-white mb-6">
                    Ubah Konten Pendek Jadi Penghasilan Nyata.
                </h1>
                <p class="text-base sm:text-lg text-zinc-400 leading-relaxed mb-9 max-w-2xl">
                    Pilih kampanye pemilik merek, buat klip terbaik, unggah bukti tayang, lalu dapatkan bayaran dari tayangan yang terverifikasi.
                </p>
                <div class="flex flex-col sm:flex-row gap-3">
                    <a href="/register" class="inline-flex justify-center items-center gap-2 px-8 py-4 rounded-2xl bg-emerald-400 text-black text-[15px] font-bold transition-all duration-300 hover:bg-emerald-300 hover:-translate-y-0.5 shadow-[0_0_30px_rgba(52,211,153,0.2)]">
                        Daftar Jadi Pembuat Konten <i data-lucide="arrow-right" class="w-4 h-4"></i>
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
                            <i data-lucide="scissors" class="w-5 h-5 text-emerald-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Klip kampanye yang cocok</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Temukan kampanye aktif, baca arahan, dan produksi konten sesuai gaya akun Anda.</p>
                </div>
                <div class="bg-white/[0.03] border border-white/[0.06] rounded-2xl p-6">
                    <div class="flex items-center gap-3 mb-4">
                        <div class="w-11 h-11 rounded-xl bg-cyan-500/10 flex items-center justify-center">
                            <i data-lucide="bar-chart-3" class="w-5 h-5 text-cyan-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Tayangan diverifikasi</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Setiap kiriman dipantau agar kinerja organik dan pembayaran tetap transparan.</p>
                </div>
                <div class="bg-white/[0.03] border border-white/[0.06] rounded-2xl p-6">
                    <div class="flex items-center gap-3 mb-4">
                        <div class="w-11 h-11 rounded-xl bg-green-500/10 flex items-center justify-center">
                            <i data-lucide="wallet" class="w-5 h-5 text-green-400"></i>
                        </div>
                        <h2 class="text-lg font-bold text-white">Tarik saldo kapan saja</h2>
                    </div>
                    <p class="text-sm text-zinc-500 leading-relaxed">Saldo dari kampanye masuk ke dasbor keuangan dan bisa dicairkan ke rekening Anda.</p>
                </div>
            </div>
        </div>
    </div>
</section>
@endsection
