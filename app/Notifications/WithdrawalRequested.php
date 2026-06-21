<?php

namespace App\Notifications;

use App\Models\Withdrawal;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Admin saat Kreator mengajukan penarikan dana.
 */
class WithdrawalRequested extends Notification
{
    use Queueable;

    public function __construct(public Withdrawal $withdrawal) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $kreator = $this->withdrawal->user;
        $amount  = 'Rp ' . number_format((float) $this->withdrawal->amount, 0, ',', '.');

        return [
            'type'    => 'withdrawal_requested',
            'icon'    => 'banknote',
            'color'   => 'amber',
            'title'   => 'Permintaan Penarikan Dana',
            'message' => "Kreator {$kreator->name} mengajukan penarikan dana sebesar {$amount}. Segera proses.",
            'url'     => route('admin.withdrawals'),
            'meta'    => [
                'withdrawal_id' => $this->withdrawal->id,
                'kreator_name'  => $kreator->name,
                'amount'        => $this->withdrawal->amount,
            ],
        ];
    }
}
