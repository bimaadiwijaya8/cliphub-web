<?php

namespace App\Notifications;

use App\Models\Withdrawal;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Kreator saat Admin memproses (approve/reject) penarikan dana.
 */
class WithdrawalProcessed extends Notification
{
    use Queueable;

    public function __construct(public Withdrawal $withdrawal) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $amount    = 'Rp ' . number_format((float) $this->withdrawal->amount, 0, ',', '.');
        $approved  = $this->withdrawal->status === 'completed';

        return [
            'type'    => 'withdrawal_processed',
            'icon'    => $approved ? 'circle-check-big' : 'circle-x',
            'color'   => $approved ? 'green' : 'red',
            'title'   => $approved ? 'Penarikan Dana Berhasil' : 'Penarikan Dana Ditolak',
            'message' => $approved
                ? "Penarikan dana kamu sebesar {$amount} telah berhasil diproses dan sedang dikirim ke rekening kamu."
                : "Penarikan dana kamu sebesar {$amount} tidak dapat diproses. Silakan hubungi admin untuk informasi lebih lanjut.",
            'url'     => route('kreator.finance'),
            'meta'    => [
                'withdrawal_id' => $this->withdrawal->id,
                'amount'        => $this->withdrawal->amount,
                'status'        => $this->withdrawal->status,
            ],
        ];
    }
}
