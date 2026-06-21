<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;

class NotificationController extends Controller
{
    public function index(Request $request)
    {
        $user = Auth::user();

        // 1. Jika request dari AJAX dropdown, kembalikan JSON (seperti biasa)
        if ($request->expectsJson()) {
            $notifications = $user->notifications()
                ->latest()
                ->limit(20)
                ->get()
                ->map(fn ($n) => [
                    'id'         => $n->id,
                    'read'       => !is_null($n->read_at),
                    'created_at' => $n->created_at->diffForHumans(),
                    'data'       => $n->data,
                ]);

            return response()->json([
                'notifications' => $notifications,
                'unread_count'  => $user->unreadNotifications()->count(),
            ]);
        }

        // 2. Jika request halaman penuh, siapkan query untuk paginasi & filter
        $query = $user->notifications();

        // Terapkan filter kategori
        $filter = $request->query('filter', 'all');
        if ($filter === 'unread') {
            $query->whereNull('read_at');
        } elseif ($filter === 'transaction') {
            $query->where(function ($q) {
                $q->where('data', 'like', '%"type":"withdrawal_requested"%')
                  ->orWhere('data', 'like', '%"type":"withdrawal_processed"%')
                  ->orWhere('data', 'like', '%"type":"topup_confirmed"%')
                  ->orWhere('data', 'like', '%"type":"escrow_%');
            });
        } elseif ($filter === 'announcement') {
            $query->where(function ($q) {
                $q->where('data', 'like', '%"type":"broadcast"%')
                  ->orWhere('data', 'like', '%"type":"campaign_new_admin"%')
                  ->orWhere('data', 'like', '%"type":"campaign_new_kreator"%');
            });
        }

        // Paginasi
        $notifications = $query->latest()->paginate(20);

        // Grouping berdasarkan tanggal
        $groupedNotifications = $notifications->getCollection()->groupBy(function($notif) {
            $date = $notif->created_at->timezone('Asia/Jakarta');
            $today = \Carbon\Carbon::today('Asia/Jakarta');
            
            if ($date->isToday()) return 'Hari Ini';
            if ($date->isYesterday()) return 'Kemarin';
            if ($date->isBetween($today->copy()->subDays(7), $today)) return 'Minggu Lalu';
            
            return $date->format('F Y');
        });

        // Set layout berdasarkan role
        $layout = 'layouts.' . $user->role;

        return view('notifications.index', compact('notifications', 'groupedNotifications', 'filter', 'layout'));
    }

    /**
     * Jumlah notifikasi yang belum dibaca (untuk polling).
     */
    public function unreadCount()
    {
        return response()->json([
            'count' => Auth::user()->unreadNotifications()->count(),
        ]);
    }

    /**
     * Tandai satu notifikasi sebagai sudah dibaca, lalu redirect ke URL terkait.
     */
    public function markRead(string $id)
    {
        $notification = Auth::user()
            ->notifications()
            ->where('id', $id)
            ->firstOrFail();

        $notification->markAsRead();

        $url = $notification->data['url'] ?? null;

        if (request()->expectsJson()) {
            return response()->json(['ok' => true]);
        }

        return $url ? redirect($url) : back();
    }

    /**
     * Tandai semua notifikasi sebagai sudah dibaca.
     */
    public function markAllRead()
    {
        Auth::user()->unreadNotifications->markAsRead();

        if (request()->expectsJson()) {
            return response()->json(['ok' => true]);
        }

        return back();
    }
}
