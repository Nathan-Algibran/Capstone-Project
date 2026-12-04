<?php

use App\Models\Species;

$photos = [
    'harimau-sumatra' => '/images/species/harimau-sumatra.png',
    'gajah-sumatra' => '/images/species/gajah-sumatra.png',
    'tapir-asia' => '/images/species/tapir-asia.png',
    'babi-hutan' => '/images/species/babi-hutan.jpg',
    'rusa-sambar' => '/images/species/rusa-sambar.jpg',
    'kuau-raja' => '/images/species/kuau-raja.jpg',
    'kambing-hutan-sumatra' => '/images/species/kambing-hutan-sumatra.jpg',
    'musang-leher-kuning' => '/images/species/musang-leher-kuning.jpg',
    'musang-akar' => '/images/species/musang-akar.jpg',
    // Will be added after download:
    'beruang-madu' => '/images/species/beruang-madu.jpg',
    'kijang-muntjak' => '/images/species/kijang-muntjak.jpg',
    'landak-raya' => '/images/species/landak-raya.jpg',
    'beruk' => '/images/species/beruk.jpg',
    'monyet-ekor-panjang' => '/images/species/monyet-ekor-panjang.jpg',
];

foreach ($photos as $slug => $url) {
    $species = Species::where('slug', $slug)->first();
    if ($species) {
        $species->update(['foto_url' => $url]);
        echo "Updated: {$species->nama_umum} -> {$url}" . PHP_EOL;
    }
}

