{{--
  Reusable Notification Dropdown
  Props:
    $colorClass  — warna accent (default: 'emerald')
    $markReadUrl — URL POST untuk mark all read (route('notifications.read-all'))
--}}
@php
    $colorClass = $colorClass ?? 'emerald';
@endphp

<div
    x-data="{
        open: false,
        notifications: [],
        unreadCount: 0,
        loading: false,

        async fetchNotifications() {
            this.loading = true;
            try {
                const res = await fetch('{{ route('notifications.index') }}', {
                    headers: { 'X-Requested-With': 'XMLHttpRequest', 'Accept': 'application/json' }
                });
                const data = await res.json();
                
                // Cek jika ada notifikasi baru (unread count bertambah)
                if (this.unreadCount !== null && data.unread_count > this.unreadCount) {
                    this.showToast();
                }

                this.notifications = data.notifications;
                this.unreadCount = data.unread_count;
            } catch(e) {}
            this.loading = false;
        },

        toastVisible: false,
        showToast() {
            this.toastVisible = true;
            setTimeout(() => {
                this.toastVisible = false;
            }, 5000);
        },

        async markRead(id, url) {
            await fetch(`/notifications/${id}/read`, {
                method: 'POST',
                headers: {
                    'X-CSRF-TOKEN': document.querySelector('meta[name=csrf-token]').content,
                    'X-Requested-With': 'XMLHttpRequest',
                    'Accept': 'application/json'
                }
            });
            this.unreadCount = Math.max(0, this.unreadCount - 1);
            this.notifications = this.notifications.map(n => n.id === id ? {...n, read: true} : n);
            if (url) window.location.href = url;
        },

        async markAllRead() {
            await fetch('{{ route('notifications.read-all') }}', {
                method: 'POST',
                headers: {
                    'X-CSRF-TOKEN': document.querySelector('meta[name=csrf-token]').content,
                    'X-Requested-With': 'XMLHttpRequest',
                    'Accept': 'application/json'
                }
            });
            this.notifications = this.notifications.map(n => ({...n, read: true}));
            this.unreadCount = 0;
        },

        toggle() {
            this.open = !this.open;
            if (this.open) this.fetchNotifications();
        },

        iconForType(type) {
            const map = {
                'submission_created':   'file-plus',
                'submission_status':    'badge-check',
                'withdrawal_requested': 'banknote',
                'withdrawal_processed': 'circle-check-big',
                'campaign_new_admin':   'megaphone',
                'campaign_new_kreator': 'sparkles',
                'topup_confirmed':      'wallet',
                'broadcast':            'bell-ring',
            };
            return map[type] || 'bell';
        },

        colorForData(data) {
            const map = {
                'green':  'text-emerald-400 bg-emerald-500/10',
                'amber':  'text-amber-400 bg-amber-500/10',
                'blue':   'text-blue-400 bg-blue-500/10',
                'red':    'text-red-400 bg-red-500/10',
                'emerald':'text-emerald-400 bg-emerald-500/10',
                'slate':  'text-slate-400 bg-slate-500/10',
                'purple': 'text-purple-400 bg-purple-500/10',
            };
            return map[data.color] || 'text-slate-400 bg-slate-500/10';
        }
    }"
    x-init="
        fetchNotifications();
        setInterval(() => fetchNotifications(), 30000);
    "
    class="relative"
    @click.outside="open = false"
>
    {{-- Bell button --}}
    <button
        @click="toggle()"
        class="relative w-10 h-10 flex items-center justify-center rounded-xl text-slate-400 hover:text-white transition-all duration-200 group"
        style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.06);"
    >
        <i data-lucide="bell" class="w-5 h-5 group-hover:scale-110 transition-transform"></i>

        {{-- Unread badge --}}
        <span
            x-show="unreadCount > 0"
            x-text="unreadCount > 9 ? '9+' : unreadCount"
            x-transition
            class="absolute -top-1 -right-1 min-w-[20px] h-[20px] px-1 rounded-full text-[10px] font-bold text-white flex items-center justify-center"
            style="background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.7);"
        ></span>
    </button>

    {{-- Dropdown --}}
    <div
        x-show="open"
        x-transition:enter="transition ease-out duration-200"
        x-transition:enter-start="opacity-0 translate-y-1 scale-95"
        x-transition:enter-end="opacity-100 translate-y-0 scale-100"
        x-transition:leave="transition ease-in duration-150"
        x-transition:leave-start="opacity-100 translate-y-0 scale-100"
        x-transition:leave-end="opacity-0 translate-y-1 scale-95"
        class="absolute right-0 top-14 w-96 z-50 rounded-2xl overflow-hidden flex flex-col"
        style="background: #111111; border: 1px solid rgba(255,255,255,0.08); box-shadow: 0 24px 60px rgba(0,0,0,0.6); max-height: min(600px, calc(100vh - 5rem));"
    >
        {{-- Header --}}
        <div class="flex-shrink-0 flex items-center justify-between px-5 py-4 border-b" style="border-color: rgba(255,255,255,0.06);">
            <div class="flex items-center gap-2.5">
                <i data-lucide="bell" class="w-4 h-4 text-emerald-400"></i>
                <span class="text-sm font-semibold text-white">Notifikasi</span>
                <span
                    x-show="unreadCount > 0"
                    x-text="unreadCount"
                    class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-red-500/20 text-red-400 border border-red-500/30"
                ></span>
            </div>
            <button
                @click="markAllRead()"
                x-show="unreadCount > 0"
                class="text-xs text-slate-400 hover:text-emerald-400 transition-colors font-medium"
            >
                Tandai semua dibaca
            </button>
        </div>

        {{-- Loading --}}
        <div x-show="loading" class="flex items-center justify-center py-10">
            <div class="w-6 h-6 border-2 border-emerald-500/30 border-t-emerald-500 rounded-full animate-spin"></div>
        </div>

        {{-- Notification list --}}
        <div x-show="!loading" class="flex-1 overflow-y-auto min-h-0" style="scrollbar-width: thin; scrollbar-color: rgba(255,255,255,0.1) transparent;">
            <template x-if="notifications.length === 0">
                <div class="flex flex-col items-center justify-center py-12 px-5 text-center">
                    <div class="w-12 h-12 rounded-2xl bg-slate-800 flex items-center justify-center mb-4">
                        <i data-lucide="bell-off" class="w-5 h-5 text-slate-600"></i>
                    </div>
                    <p class="text-sm font-medium text-slate-400">Tidak ada notifikasi</p>
                    <p class="text-xs text-slate-600 mt-1">Kami akan memberitahumu saat ada pembaruan penting.</p>
                </div>
            </template>

            <template x-for="notif in notifications" :key="notif.id">
                <div
                    @click="markRead(notif.id, notif.data.url)"
                    :class="notif.read ? 'opacity-60' : 'bg-white/[0.02]'"
                    class="flex items-start gap-4 px-5 py-4 hover:bg-white/[0.04] cursor-pointer transition-colors border-b"
                    style="border-color: rgba(255,255,255,0.04);"
                >
                    {{-- Icon --}}
                    <div
                        :class="colorForData(notif.data)"
                        class="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0 mt-0.5"
                    >
                        <i :data-lucide="notif.data.icon || iconForType(notif.data.type)" class="w-4 h-4"></i>
                    </div>

                    {{-- Content --}}
                    <div class="flex-1 min-w-0">
                        <div class="flex items-start justify-between gap-2">
                            <p class="text-sm font-semibold text-white leading-tight" x-text="notif.data.title"></p>
                            <span x-show="!notif.read" class="w-2 h-2 rounded-full bg-emerald-400 flex-shrink-0 mt-1"></span>
                        </div>
                        <p class="text-xs text-slate-400 mt-1.5 leading-relaxed line-clamp-3" x-text="notif.data.message"></p>
                        <p class="text-[11px] text-slate-500 mt-2 font-medium flex items-center gap-1.5">
                            <i data-lucide="clock" class="w-3 h-3"></i>
                            <span x-text="notif.created_at"></span>
                        </p>
                    </div>
                </div>
            </template>
        </div>

        {{-- Footer --}}
        <div class="flex-shrink-0 border-t bg-black/20" style="border-color: rgba(255,255,255,0.06);">
            <a href="{{ route('notifications.index') }}" class="block px-5 py-3 text-xs text-emerald-400 hover:bg-white/[0.02] text-center font-medium transition-colors">
                Lihat Semua Notifikasi
            </a>
        </div>
    </div>

    {{-- Toast Notification --}}
    <template x-teleport="body">
        <div
            x-show="toastVisible"
            x-transition:enter="transition ease-out duration-300"
            x-transition:enter-start="opacity-0 translate-y-4 scale-95"
            x-transition:enter-end="opacity-100 translate-y-0 scale-100"
            x-transition:leave="transition ease-in duration-200"
            x-transition:leave-start="opacity-100 translate-y-0 scale-100"
            x-transition:leave-end="opacity-0 translate-y-4 scale-95"
            class="fixed bottom-6 right-6 z-[100] flex items-center gap-3 px-4 py-3 rounded-2xl shadow-2xl min-w-[300px] max-w-sm"
            style="background: #18181b; border: 1px solid rgba(16,185,129,0.3); box-shadow: 0 20px 40px rgba(0,0,0,0.6);"
        >
            <div class="w-9 h-9 rounded-full bg-emerald-500/20 flex items-center justify-center flex-shrink-0 animate-pulse">
                <i data-lucide="bell-ring" class="w-4 h-4 text-emerald-400"></i>
            </div>
            <div class="flex-1 min-w-0">
                <p class="text-sm font-semibold text-white leading-tight">Notifikasi Baru</p>
                <p class="text-[11px] text-slate-400 mt-0.5 leading-relaxed">Kamu mendapat pemberitahuan baru.</p>
            </div>
            <button @click="toastVisible = false" class="flex-shrink-0 ml-1 text-slate-500 hover:text-white transition-colors p-1">
                <i data-lucide="x" class="w-4 h-4"></i>
            </button>
        </div>
    </template>
</div>
