<?php

namespace App\Notifications;

use App\Models\Submission;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Kreator saat Brand atau Admin mengubah status submission-nya.
 */
class SubmissionStatusUpdated extends Notification
{
    use Queueable;

    public function __construct(
        public Submission $submission,
        public string $actor, // 'brand' | 'admin'
    ) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $status   = $this->submission->status;
        $campaign = $this->submission->campaign;
        $reward   = 'Rp ' . number_format((float) $this->submission->estimated_reward, 0, ',', '.');

        [$title, $message, $icon, $color] = match (true) {
            $status === 'approved_by_brand' => [
                'Submission Disetujui Brand',
                "Submission kamu pada campaign \"{$campaign->title}\" disetujui brand! Sedang menunggu persetujuan admin.",
                'check-circle',
                'amber',
            ],
            $status === 'approved_by_admin' => [
                'Submission Disetujui!',
                "Submission kamu pada campaign \"{$campaign->title}\" disetujui admin! {$reward} berhasil ditambahkan ke saldo kamu.",
                'badge-check',
                'green',
            ],
            $status === 'rejected_by_brand' => [
                'Submission Ditolak Brand',
                "Submission kamu pada campaign \"{$campaign->title}\" ditolak brand. Alasan: " . ($this->submission->rejection_reason ?? '-'),
                'x-circle',
                'red',
            ],
            $status === 'rejected_by_admin' => [
                'Submission Ditolak Admin',
                "Submission kamu pada campaign \"{$campaign->title}\" ditolak admin. Alasan: " . ($this->submission->rejection_reason ?? '-'),
                'x-circle',
                'red',
            ],
            default => [
                'Status Submission Diperbarui',
                "Status submission kamu pada campaign \"{$campaign->title}\" telah diperbarui.",
                'refresh-cw',
                'slate',
            ],
        };

        return [
            'type'    => 'submission_status',
            'icon'    => $icon,
            'color'   => $color,
            'title'   => $title,
            'message' => $message,
            'url'     => route('kreator.submissions'),
            'meta'    => [
                'submission_id' => $this->submission->id,
                'campaign_name' => $campaign->title,
                'status'        => $status,
            ],
        ];
    }
}
