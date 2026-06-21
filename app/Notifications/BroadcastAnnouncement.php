<?php

namespace App\Notifications;

use App\Models\Broadcast as BroadcastModel;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Notifikasi broadcast dari Admin ke pengguna.
 */
class BroadcastAnnouncement extends Notification
{
    use Queueable;

    public function __construct(public BroadcastModel $broadcast) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $colorMap = [
            'info'      => 'blue',
            'warning'   => 'amber',
            'important' => 'red',
            'promo'     => 'purple',
        ];

        $iconMap = [
            'info'      => 'info',
            'warning'   => 'triangle-alert',
            'important' => 'alert-octagon',
            'promo'     => 'sparkles',
        ];

        return [
            'type'         => 'broadcast',
            'broadcast_id' => $this->broadcast->id,
            'icon'         => $iconMap[$this->broadcast->type] ?? 'bell',
            'color'        => $colorMap[$this->broadcast->type] ?? 'slate',
            'title'        => $this->broadcast->title,
            'message'      => $this->broadcast->message,
            'url'          => null, // broadcast tidak redirect ke mana-mana
            'meta'         => [
                'broadcast_type' => $this->broadcast->type,
                'sent_by'        => $this->broadcast->admin->name ?? 'Admin',
            ],
        ];
    }
}
