<?php

namespace App\Notifications;

use App\Models\Campaign;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Kreator saat Brand membatalkan campaign yang memiliki submission mereka.
 */
class CampaignCancelled extends Notification
{
    use Queueable;

    public function __construct(public Campaign $campaign) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        return [
            'type'    => 'campaign_cancelled',
            'icon'    => 'ban',
            'color'   => 'red',
            'title'   => 'Campaign Dibatalkan',
            'message' => "Campaign \"{$this->campaign->title}\" telah dibatalkan oleh brand. Submission kamu pada campaign ini otomatis ditolak.",
            'url'     => route('kreator.submissions'),
            'meta'    => [
                'campaign_id'   => $this->campaign->id,
                'campaign_name' => $this->campaign->title,
            ],
        ];
    }
}
