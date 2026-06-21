<?php

namespace App\Notifications;

use App\Models\Campaign;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Admin dan SEMUA Kreator saat Brand membuat campaign baru.
 * Admin: untuk review / moderasi
 * Kreator: agar tau ada peluang campaign baru
 */
class CampaignCreated extends Notification
{
    use Queueable;

    public function __construct(
        public Campaign $campaign,
        public string $recipientRole, // 'admin' | 'kreator'
    ) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $brand  = $this->campaign->user;
        $budget = 'Rp ' . number_format((float) $this->campaign->budget, 0, ',', '.');

        if ($this->recipientRole === 'admin') {
            return [
                'type'    => 'campaign_new_admin',
                'icon'    => 'megaphone',
                'color'   => 'blue',
                'title'   => 'Campaign Baru Masuk',
                'message' => "Brand {$brand->name} baru saja membuat campaign \"{$this->campaign->title}\" dengan budget {$budget}.",
                'url'     => route('admin.campaigns'),
                'meta'    => [
                    'campaign_id'   => $this->campaign->id,
                    'campaign_name' => $this->campaign->title,
                    'brand_name'    => $brand->name,
                ],
            ];
        }

        // Untuk kreator
        return [
            'type'    => 'campaign_new_kreator',
            'icon'    => 'sparkles',
            'color'   => 'emerald',
            'title'   => 'Campaign Baru Tersedia!',
            'message' => "Campaign baru \"{$this->campaign->title}\" dari Brand {$brand->name} kini tersedia. Segera daftar!",
            'url'     => route('kreator.campaigns'),
            'meta'    => [
                'campaign_id'   => $this->campaign->id,
                'campaign_name' => $this->campaign->title,
                'brand_name'    => $brand->name,
                'budget'        => $this->campaign->budget,
            ],
        ];
    }
}
