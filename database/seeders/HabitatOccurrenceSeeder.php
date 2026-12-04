<?php

namespace Database\Seeders;

use App\Models\HabitatOccurrence;
use App\Models\Species;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\Log;

class HabitatOccurrenceSeeder extends Seeder
{
    public function run(): void
    {
        $jsonPath = base_path('habitat_occurrences.json');

        if (! file_exists($jsonPath)) {
            $this->command->error("File habitat_occurrences.json tidak ditemukan di root project.");
            return;
        }

        $data = json_decode(file_get_contents($jsonPath), true);

        if (! $data) {
            $this->command->error("Gagal parse habitat_occurrences.json.");
            return;
        }

        $totalInserted = 0;

        foreach ($data as $slug => $speciesData) {
            $species = Species::where('slug', $slug)->first();

            if (! $species) {
                $this->command->warn("Spesies '{$slug}' tidak ditemukan di database. Skip.");
                continue;
            }

            $occurrences = $speciesData['occurrences'] ?? [];

            if (empty($occurrences)) {
                $this->command->info("  {$species->nama_umum}: 0 titik (skip)");
                continue;
            }

            // Filter: buang koordinat (0,0), duplikat, dan titik di luar daratan Sumatra
            $filtered = collect($occurrences)
                ->filter(fn ($o) => ! ($o['lat'] == 0.0 && $o['lng'] == 0.0))
                ->filter(fn ($o) => $this->isOnSumatraMainland($o['lat'], $o['lng']))
                ->unique('gbif_id')
                ->values();

            $records = $filtered->map(fn ($o) => [
                'species_id' => $species->id,
                'lat' => $o['lat'],
                'lng' => $o['lng'],
                'year' => $o['year'],
                'basis' => $o['basis'],
                'dataset' => mb_substr($o['dataset'] ?? '', 0, 255),
                'locality' => mb_substr($o['locality'] ?? '', 0, 255),
                'gbif_id' => $o['gbif_id'],
                'created_at' => now(),
                'updated_at' => now(),
            ])->toArray();

            // Insert in chunks
            foreach (array_chunk($records, 100) as $chunk) {
                HabitatOccurrence::insertOrIgnore($chunk);
            }

            $count = count($records);
            $totalInserted += $count;
            $this->command->info("  {$species->nama_umum}: {$count} titik habitat (GBIF)");
        }

        $this->command->info("\nTotal: {$totalInserted} titik habitat berhasil di-seed.");
    }

    /**
     * Cek apakah koordinat berada di daratan Pulau Sumatra.
     * Menggunakan pita lintang dengan batas bujur kasar.
     */
    private function isOnSumatraMainland(float $lat, float $lng): bool
    {
        if (abs($lat) < 0.01 && abs($lng - 102) < 1) {
            return false;
        }

        $bands = [
            [4.5, 5.9, 95.0, 97.9],
            [2.5, 4.5, 96.5, 99.5],
            [1.0, 2.5, 98.0, 100.0],
            [0.0, 1.0, 99.0, 102.5],
            [-1.0, 0.0, 100.0, 104.0],
            [-2.5, -1.0, 101.0, 104.8],
            [-3.5, -2.5, 101.5, 105.2],
            [-4.5, -3.5, 103.0, 105.5],
            [-5.5, -4.5, 103.5, 105.8],
            [-6.0, -5.5, 104.0, 105.9],
        ];

        foreach ($bands as [$minLat, $maxLat, $minLng, $maxLng]) {
            if ($lat >= $minLat && $lat < $maxLat && $lng >= $minLng && $lng <= $maxLng) {
                return true;
            }
        }

        return false;
    }
}

