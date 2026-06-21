<?php

namespace App\Notifications;

use App\Models\Submission;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Admin + Brand saat Kreator membuat submission baru.
 */
class SubmissionCreated extends Notification
{
    use Queueable;

    public function __construct(public Submission $submission) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $kreator  = $this->submission->user;
        $campaign = $this->submission->campaign;

        return [
            'type'    => 'submission_created',
            'icon'    => 'file-plus',
            'color'   => 'blue',
            'title'   => 'Submission Baru',
            'message' => "Kreator {$kreator->name} mengajukan submission untuk campaign \"{$campaign->title}\".",
            'url'     => route('admin.submissions.show', $this->submission->id),
            'meta'    => [
                'kreator_name'  => $kreator->name,
                'campaign_name' => $campaign->title,
                'submission_id' => $this->submission->id,
            ],
        ];
    }
}
