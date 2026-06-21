<!-- Footer modern, minimal -->
<footer class="border-t border-white/[0.04] pt-16 pb-8" data-aos="fade-up">
    <div class="max-w-6xl mx-auto px-5 sm:px-8">
        <div class="grid grid-cols-2 md:grid-cols-5 gap-10 mb-14">
            
            <!-- Kolom 1: Brand -->
            <div class="col-span-2 md:col-span-2">
                <div class="flex items-center gap-2.5 mb-5">
                    <div class="w-7 h-7 rounded-lg bg-gradient-to-br from-emerald-400 to-green-600 flex items-center justify-center">
                        <i data-lucide="play" class="w-3.5 h-3.5 text-white fill-white"></i>
                    </div>
                    <span class="font-extrabold text-base tracking-tight text-white">
                        Clip<span class="text-emerald-400">Hub</span>
                    </span>
                </div>
                <p class="text-zinc-600 text-sm leading-relaxed mb-5 max-w-xs">
                    Platform distribusi Konten Buatan Pengguna berbasis kinerja no. 1 di Indonesia. Hubungkan Pemilik Merek dengan ribuan Pembuat Konten untuk konversi maksimal.
                </p>
                <div class="flex gap-3">
                    <a href="#" class="w-9 h-9 rounded-lg bg-white/[0.03] border border-white/[0.06] flex items-center justify-center text-zinc-600 hover:text-white hover:bg-white/[0.06] transition-all duration-200">
                        <i data-lucide="twitter" class="w-4 h-4"></i>
                    </a>
                    <a href="#" class="w-9 h-9 rounded-lg bg-white/[0.03] border border-white/[0.06] flex items-center justify-center text-zinc-600 hover:text-white hover:bg-white/[0.06] transition-all duration-200">
                        <i data-lucide="instagram" class="w-4 h-4"></i>
                    </a>
                    <a href="#" class="w-9 h-9 rounded-lg bg-white/[0.03] border border-white/[0.06] flex items-center justify-center text-zinc-600 hover:text-white hover:bg-white/[0.06] transition-all duration-200">
                        <i data-lucide="youtube" class="w-4 h-4"></i>
                    </a>
                </div>
            </div>

            <!-- Kolom 2: Pengguna -->
            <div>
                <h3 class="text-xs font-bold text-zinc-400 uppercase tracking-wider mb-4">Pengguna</h3>
                <ul class="space-y-3">
                    <li><a href="{{ route('landing.kreator') }}" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Untuk Pembuat Konten</a></li>
                    <li><a href="{{ route('landing.brand') }}" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Untuk Pemilik Merek</a></li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Sistem RPM</a></li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Anti-Penipuan</a></li>
                </ul>
            </div>

            <!-- Kolom 3: Perusahaan -->
            <div>
                <h3 class="text-xs font-bold text-zinc-400 uppercase tracking-wider mb-4">Perusahaan</h3>
                <ul class="space-y-3">
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Tentang Kami</a></li>
                    <li>
                        <a href="#" class="inline-flex items-center text-zinc-600 hover:text-zinc-300 text-sm transition-colors">
                            Karir <span class="ml-1.5 py-0.5 px-1.5 bg-emerald-500/10 text-emerald-400 text-[10px] font-bold rounded-full">Rekrutmen</span>
                        </a>
                    </li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Blog</a></li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Kontak</a></li>
                </ul>
            </div>

            <!-- Kolom 4: Legal -->
            <div>
                <h3 class="text-xs font-bold text-zinc-400 uppercase tracking-wider mb-4">Legal</h3>
                <ul class="space-y-3">
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Syarat & Ketentuan</a></li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Privasi</a></li>
                    <li><a href="#" class="text-zinc-600 hover:text-zinc-300 text-sm transition-colors">Keamanan</a></li>
                </ul>
            </div>
        </div>

        <!-- Bottom Bar -->
        <div class="pt-6 border-t border-white/[0.04] flex flex-col sm:flex-row justify-between items-center gap-3">
            <p class="text-zinc-700 text-xs">
                &copy; {{ date('Y') }} ClipHub Inc. Seluruh hak cipta dilindungi.
            </p>
            <div class="flex items-center gap-1.5 text-xs text-zinc-700">
                <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 shadow-[0_0_6px_rgba(52,211,153,0.6)]"></span>
                Sistem Operasional
            </div>
        </div>
    </div>
</footer>
