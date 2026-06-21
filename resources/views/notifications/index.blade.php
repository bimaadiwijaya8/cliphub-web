@extends($layout)
@section('title', 'Notifikasi')
@section('page_title', 'Notifikasi')
@section('page_subtitle', 'Semua pemberitahuan dan aktivitas terbaru')

@section('content')
<div class="max-w-4xl mx-auto" x-data="{
    activeModal: null,
    openModal(data) {
        this.activeModal = data;
    },
    closeModal() {
        this.activeModal = null;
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
}">

    {{-- Tabs / Filter --}}
    <div class="flex flex-wrap gap-2 mb-6">
        @foreach([
            'all'          => ['label' => 'Semua', 'icon' => 'layers'],
            'unread'       => ['label' => 'Belum Dibaca', 'icon' => 'mail-unread'],
            'transaction'  => ['label' => 'Transaksi', 'icon' => 'arrow-right-left'],
            'announcement' => ['label' => 'Pengumuman', 'icon' => 'megaphone']
        ] as $k => $v)
            <a href="{{ route('notifications.index', ['filter' => $k]) }}"
               class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all duration-200 border 
               {{ $filter === $k 
                  ? 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30' 
                  : 'bg-neutral-900/60 text-slate-400 border-neutral-800/60 hover:bg-neutral-800 hover:text-white' }}">
                <i data-lucide="{{ $v['icon'] }}" class="w-3.5 h-3.5"></i>
                {{ $v['label'] }}
            </a>
        @endforeach
        
        <form method="POST" action="{{ route('notifications.read-all') }}" class="ml-auto">
            @csrf
            <button type="submit" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold transition-all duration-200 bg-neutral-900/60 text-slate-400 border border-neutral-800/60 hover:text-emerald-400">
                <i data-lucide="check-check" class="w-3.5 h-3.5"></i>
                Tandai Semua Dibaca
            </button>
        </form>
    </div>

    {{-- Content --}}
    @if($notifications->isEmpty())
        <div class="flex flex-col items-center justify-center py-20 px-6 text-center bg-neutral-900/60 border border-neutral-800/60 rounded-2xl">
            <div class="w-14 h-14 rounded-2xl bg-neutral-800 flex items-center justify-center mb-4">
                <i data-lucide="bell-off" class="w-6 h-6 text-slate-600"></i>
            </div>
            <p class="text-base font-semibold text-white">Tidak ada notifikasi</p>
            <p class="text-xs text-slate-500 mt-1">Kamu belum memiliki notifikasi dalam kategori ini.</p>
        </div>
    @else
        <div class="space-y-8">
            @foreach($groupedNotifications as $dateGroup => $notifs)
                <div>
                    {{-- Header Tanggal --}}
                    <div class="flex items-center gap-3 mb-3">
                        <h4 class="text-xs font-bold text-slate-400 uppercase tracking-wider">{{ $dateGroup }}</h4>
                        <div class="flex-1 h-px bg-neutral-800"></div>
                    </div>

                    {{-- List Item --}}
                    <div class="bg-neutral-900/60 border border-neutral-800/60 rounded-2xl overflow-hidden divide-y divide-neutral-800/60">
                        @foreach($notifs as $n)
                            @php 
                                $isUnread = is_null($n->read_at);
                                $data = $n->data;
                                $hasUrl = !empty($data['url']);
                                $formAction = route('notifications.read', $n->id);
                            @endphp

                            <div class="flex items-start gap-4 px-5 py-4 transition-colors {{ $isUnread ? 'bg-white/[0.02]' : 'opacity-70 hover:opacity-100 hover:bg-white/[0.01]' }}">
                                
                                {{-- Icon (diproses via alpine untuk simplisitas) --}}
                                <div class="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0 mt-0.5"
                                     :class="colorForData({{ json_encode($data) }})">
                                    <i :data-lucide="iconForType('{{ $data['type'] ?? '' }}')" class="w-4 h-4"></i>
                                </div>

                                {{-- Text Content --}}
                                <div class="flex-1 min-w-0">
                                    <div class="flex justify-between items-start gap-2">
                                        <p class="text-sm font-semibold text-white">{{ $data['title'] ?? 'Notifikasi' }}</p>
                                        @if($isUnread)
                                            <span class="w-2 h-2 rounded-full bg-emerald-400 flex-shrink-0 mt-1.5 shadow-[0_0_8px_rgba(52,211,153,0.8)]"></span>
                                        @endif
                                    </div>
                                    <p class="text-xs text-slate-400 mt-1.5 leading-relaxed">{{ $data['message'] ?? '' }}</p>
                                    
                                    <div class="mt-3 flex items-center justify-between">
                                        <div class="flex items-center gap-3">
                                            <span class="text-[11px] text-slate-500 font-medium flex items-center gap-1.5">
                                                <i data-lucide="clock" class="w-3 h-3"></i>
                                                {{ $n->created_at->format('H:i') }}
                                            </span>
                                        </div>

                                        {{-- Action Button --}}
                                        <form method="POST" action="{{ $formAction }}" class="shrink-0">
                                            @csrf
                                            @if($hasUrl)
                                                <button type="submit" class="text-[11px] font-semibold text-emerald-400 hover:text-emerald-300 transition-colors flex items-center gap-1">
                                                    Lihat Detail <i data-lucide="chevron-right" class="w-3 h-3"></i>
                                                </button>
                                            @else
                                                @if($isUnread)
                                                    <button type="submit" class="text-[11px] font-semibold text-slate-400 hover:text-white transition-colors">
                                                        Tandai Dibaca
                                                    </button>
                                                @endif
                                                <button type="button" @click.prevent="openModal({{ json_encode($data) }})" 
                                                        class="ml-3 text-[11px] font-semibold text-blue-400 hover:text-blue-300 transition-colors">
                                                    Baca Penuh
                                                </button>
                                            @endif
                                        </form>
                                    </div>
                                </div>
                            </div>
                        @endforeach
                    </div>
                </div>
            @endforeach
        </div>

        {{-- Pagination --}}
        <div class="mt-6 flex justify-center">
            {{ $notifications->appends(request()->query())->links() }}
        </div>
    @endif

    {{-- Quick View Modal (Untuk pesan panjang/broadcast) --}}
    <div x-show="activeModal !== null" style="display: none;" class="fixed inset-0 z-[100] flex items-center justify-center p-4 sm:p-6">
        <!-- Backdrop -->
        <div x-show="activeModal !== null"
             x-transition:enter="transition ease-out duration-300"
             x-transition:enter-start="opacity-0"
             x-transition:enter-end="opacity-100"
             x-transition:leave="transition ease-in duration-200"
             x-transition:leave-start="opacity-100"
             x-transition:leave-end="opacity-0"
             @click="closeModal()"
             class="absolute inset-0 bg-black/80 backdrop-blur-sm"></div>

        <!-- Modal Panel -->
        <div x-show="activeModal !== null"
             x-transition:enter="transition ease-out duration-300"
             x-transition:enter-start="opacity-0 translate-y-8 scale-95"
             x-transition:enter-end="opacity-100 translate-y-0 scale-100"
             x-transition:leave="transition ease-in duration-200"
             x-transition:leave-start="opacity-100 translate-y-0 scale-100"
             x-transition:leave-end="opacity-0 translate-y-8 scale-95"
             class="relative w-full max-w-lg bg-[#111] border border-neutral-800 rounded-2xl shadow-2xl overflow-hidden flex flex-col max-h-[90vh]">
            
            <div class="px-6 py-4 border-b border-neutral-800 flex items-center justify-between shrink-0">
                <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-lg flex items-center justify-center" :class="colorForData(activeModal || {})">
                        <i :data-lucide="iconForType((activeModal || {}).type)" class="w-4 h-4"></i>
                    </div>
                    <h3 class="text-sm font-bold text-white" x-text="(activeModal || {}).title"></h3>
                </div>
                <button @click="closeModal()" class="text-slate-500 hover:text-white transition-colors p-1 rounded-lg hover:bg-white/5">
                    <i data-lucide="x" class="w-5 h-5"></i>
                </button>
            </div>

            <div class="px-6 py-6 overflow-y-auto" style="scrollbar-width: thin; scrollbar-color: rgba(255,255,255,0.1) transparent;">
                <p class="text-sm text-slate-300 leading-relaxed whitespace-pre-wrap" x-text="(activeModal || {}).message"></p>
                
                <template x-if="activeModal && activeModal.meta && activeModal.meta.sent_by">
                    <div class="mt-6 pt-4 border-t border-neutral-800 flex items-center gap-2 text-xs text-slate-500">
                        <i data-lucide="user" class="w-3.5 h-3.5"></i>
                        <span>Dikirim oleh: <span class="font-semibold text-slate-300" x-text="activeModal.meta.sent_by"></span></span>
                    </div>
                </template>
            </div>

            <div class="px-6 py-4 border-t border-neutral-800 bg-black/20 flex justify-end shrink-0">
                <button @click="closeModal()" class="px-5 py-2 rounded-xl text-sm font-semibold text-white bg-neutral-800 hover:bg-neutral-700 transition-colors">
                    Tutup
                </button>
            </div>
        </div>
    </div>

</div>
@endsection
