<?php

namespace Database\Seeders;

use App\Models\Setting;
use Illuminate\Database\Seeder;

class SettingsSeeder extends Seeder
{
    public function run(): void
    {
        $defaults = [
            // Komisi
            ['key' => 'commission_brand',       'value' => '10',        'group' => 'commission'],
            ['key' => 'commission_kreator',      'value' => '5',         'group' => 'commission'],
            ['key' => 'min_payout',              'value' => '100000',    'group' => 'commission'],
            ['key' => 'max_campaign_budget',     'value' => '500000000', 'group' => 'commission'],

            // Maintenance
            ['key' => 'maintenance_mode',        'value' => '0',         'group' => 'maintenance'],
            ['key' => 'maintenance_message',     'value' => 'Platform sedang dalam pemeliharaan. Silakan coba lagi nanti.', 'group' => 'maintenance'],
        ];

        foreach ($defaults as $setting) {
            Setting::firstOrCreate(['key' => $setting['key']], [
                'value' => $setting['value'],
                'group' => $setting['group'],
            ]);
        }
    }
}
