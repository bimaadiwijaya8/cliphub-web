<?php

namespace App\Notifications;

use App\Models\Deposit;
use Illuminate\Bus\Queueable;
use Illuminate\Notifications\Notification;

/**
 * Dikirim ke Brand saat top-up saldo berhasil dikonfirmasi.
 */
class TopupConfirmed extends Notification
{
    use Queueable;

    public function __construct(public Deposit $deposit) {}

    public function via(object $notifiable): array
    {
        return ['database'];
    }

    public function toArray(object $notifiable): array
    {
        $amount = 'Rp ' . number_format((float) $this->deposit->amount, 0, ',', '.');

        return [
            'type'    => 'topup_confirmed',
            'icon'    => 'wallet',
            'color'   => 'green',
            'title'   => 'Top-Up Berhasil',
            'message' => "Top-up saldo sebesar {$amount} berhasil dikonfirmasi. Saldo kamu sudah diperbarui.",
            'url'     => route('brand.finance'),
            'meta'    => [
                'deposit_id' => $this->deposit->id,
                'amount'     => $this->deposit->amount,
            ],
        ];
    }
}
