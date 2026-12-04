<?php

use App\Models\HabitatOccurrence;

/**
 * Rough Sumatra mainland boundary check.
 * Returns true if coordinate is likely ON Sumatra mainland,
 * false if likely in ocean/sea/offshore islands.
 */
function isOnSumatraMainland(float $lat, float $lng): bool
{
    // Reject obvious centroid/generic coordinates
    if (abs($lat) < 0.01 && abs($lng - 102) < 1) return false;

    // Latitude bands with approximate longitude boundaries of Sumatra coast
    // [min_lat, max_lat, min_lng, max_lng]
    $bands = [
        // Aceh (north tip)
        [4.5, 5.9, 95.0, 97.9],
        // North Sumatra upper
        [2.5, 4.5, 96.5, 99.5],
        // North Sumatra / West Sumatra
        [1.0, 2.5, 98.0, 100.0],
        // West Sumatra / Riau
        [0.0, 1.0, 99.0, 102.5],
        // Riau / Jambi
        [-1.0, 0.0, 100.0, 104.0],
        // Jambi / South Sumatra
        [-2.5, -1.0, 101.0, 104.8],
        // South Sumatra / Bengkulu
        [-3.5, -2.5, 101.5, 105.2],
        // Lampung upper
        [-4.5, -3.5, 103.0, 105.5],
        // Lampung lower
        [-5.5, -4.5, 103.5, 105.8],
        // Lampung tip
        [-6.0, -5.5, 104.0, 105.9],
    ];

    foreach ($bands as [$minLat, $maxLat, $minLng, $maxLng]) {
        if ($lat >= $minLat && $lat < $maxLat && $lng >= $minLng && $lng <= $maxLng) {
            return true;
        }
    }

    return false;
}

// Check all records
$all = HabitatOccurrence::all();
$toDelete = [];
$kept = 0;

foreach ($all as $record) {
    if (!isOnSumatraMainland((float)$record->lat, (float)$record->lng)) {
        $toDelete[] = $record->id;
        echo "REMOVE: id={$record->id} ({$record->lat}, {$record->lng}) - species_id={$record->species_id}" . PHP_EOL;
    } else {
        $kept++;
    }
}

echo PHP_EOL . "Summary:" . PHP_EOL;
echo "  Keep: {$kept}" . PHP_EOL;
echo "  Remove: " . count($toDelete) . PHP_EOL;

if (count($toDelete) > 0) {
    HabitatOccurrence::whereIn('id', $toDelete)->delete();
    echo "  Deleted " . count($toDelete) . " offshore/water records." . PHP_EOL;
}

echo "  Remaining: " . HabitatOccurrence::count() . PHP_EOL;

